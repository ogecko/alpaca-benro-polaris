#!/usr/bin/env python3
"""
iss_frames.py - pick the best frames of a satellite (ISS) pass captured as a FITS sequence, and stack them.

Each frame: the brightest blob is taken as the target (the mount was tracking it). It is scored on sharpness
(gradient energy over intensity energy in a crop around it -- detail, not just brightness) and penalised for
saturated pixels (a clipped core has no detail left). The best frames are written as enlarged PNG crops, and the
best K within a few seconds of the best (the ISS turns as it passes) are aligned to sub-pixel by cross-correlation and averaged into a stack (less noise; detail kept as long as
the seeing/tracking blur in those frames was small).

Needs only numpy + scipy (no astropy / PIL / matplotlib): FITS and PNG are read/written here directly.

Usage
-----
  python utility/iss_frames.py <fits_dir> [-o out_dir] [-n 12] [-k 8] [--crop 128] [--scale 8] [--view 48] [--window 2]

Outputs in out_dir (default <fits_dir>/iss_review):
  frames.csv        per-frame metrics, ranked
  best_XX_<file>.png the top n crops (stretched, enlarged)
  stack_top<k>.png   the top k frames aligned and averaged
  contact.png        all top-n crops side by side
"""
import argparse
import csv
import glob
import os
import struct
import sys
import zlib

import numpy as np
from scipy import ndimage

SAT_ADU = 65000          # at or above: clipped
MIN_BLOB_PX = 6          # smaller: noise / hot pixel, not the target


# ------------------------------------------------------------------------------------------------- I/O
def read_fits(path):
    """(header dict, image float array) for a 2-D 16-bit FITS (SharpCap's MONO16)."""
    with open(path, 'rb') as f:
        b = f.read()
    hdr, i = {}, 0
    while True:
        card = b[i:i + 80].decode('ascii', 'replace')
        i += 80
        key = card[:8].strip()
        if card[8:10] == '= ':
            hdr[key] = card[10:].split('/')[0].strip().strip("'").strip()
        if key == 'END':
            break
    i = ((i + 2879) // 2880) * 2880
    w, h, bitpix = int(hdr['NAXIS1']), int(hdr['NAXIS2']), int(hdr['BITPIX'])
    dt = {16: '>i2', -32: '>f4', 32: '>i4', 8: 'u1'}[bitpix]
    n = w * h * abs(bitpix) // 8
    d = np.frombuffer(b[i:i + n], dt).astype(float)
    d = d * float(hdr.get('BSCALE', 1)) + float(hdr.get('BZERO', 0))
    return hdr, d.reshape(h, w)


def write_png(path, img8):
    """8-bit greyscale PNG."""
    h, w = img8.shape
    raw = b''.join(b'\x00' + img8[y].tobytes() for y in range(h))

    def chunk(tag, data):
        c = tag + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)))
        f.write(chunk(b'IDAT', zlib.compress(raw, 9)))
        f.write(chunk(b'IEND', b''))


def stretch(img, scale=1, gamma=0.5, view=None):
    """Background-subtracted image -> 8-bit: 0 at the background, white at the peak, gamma, centre view px, enlarged."""
    if view and view < img.shape[0]:
        o = (img.shape[0] - view) // 2
        img = img[o:o + view, o:o + view]
    lo = np.median(img)
    hi = img.max() if img.max() > lo else lo + 1
    v = np.clip((img - lo) / (hi - lo), 0, 1) ** gamma
    v = (v * 255).astype(np.uint8)
    if scale > 1:
        v = np.kron(v, np.ones((scale, scale), dtype=np.uint8))
    return v


# ------------------------------------------------------------------------------------------------- analysis
def find_target(d, crop):
    """Brightest blob: (cx, cy, flux, area, n_saturated, crop array background-subtracted) or None."""
    bg = np.median(d[::8, ::8])
    noise = 1.4826 * np.median(np.abs(d[::8, ::8] - bg))
    lab, n = ndimage.label(d > bg + max(10 * noise, 200))
    if n == 0:
        return None
    sums = ndimage.sum(d - bg, lab, index=np.arange(1, n + 1))
    areas = ndimage.sum(np.ones_like(d), lab, index=np.arange(1, n + 1))
    ok = np.where(areas >= MIN_BLOB_PX)[0]
    if len(ok) == 0:
        return None
    j = ok[np.argmax(sums[ok])] + 1
    cy, cx = ndimage.center_of_mass(np.clip(d - bg, 0, None), lab, j)
    half = crop // 2
    y0, x0 = int(round(cy)) - half, int(round(cx)) - half
    if y0 < 0 or x0 < 0 or y0 + crop > d.shape[0] or x0 + crop > d.shape[1]:
        return None                                          # too near the edge for a full crop
    c = d[y0:y0 + crop, x0:x0 + crop] - bg
    nsat = int(np.sum(d[y0:y0 + crop, x0:x0 + crop] >= SAT_ADU))
    return cx, cy, float(sums[j - 1]), int(areas[j - 1]), nsat, c, noise


def sharpness(c):
    """Gradient energy / intensity energy over the target (above 5% of its peak): high for fine detail."""
    peak = c.max()
    if peak <= 0:
        return 0.0
    m = c > 0.05 * peak
    gy, gx = np.gradient(ndimage.gaussian_filter(c, 0.7))
    return float(np.sum((gx ** 2 + gy ** 2)[m]) / np.sum((c ** 2)[m]))


def register(ref, img, up=10):
    """Sub-pixel shift (dy, dx) aligning img to ref, by FFT cross-correlation refined on an upsampled peak."""
    F = np.fft.fft2(ref) * np.conj(np.fft.fft2(img))
    cc = np.fft.fftshift(np.real(np.fft.ifft2(F / (np.abs(F) + 1e-9))))
    py, px = np.unravel_index(np.argmax(cc), cc.shape)
    win = cc[max(py - 2, 0):py + 3, max(px - 2, 0):px + 3]
    fine = ndimage.zoom(win, up, order=3)
    fy, fx = np.unravel_index(np.argmax(fine), fine.shape)
    dy = max(py - 2, 0) + fy / up - cc.shape[0] // 2
    dx = max(px - 2, 0) + fx / up - cc.shape[1] // 2
    return dy, dx


# ------------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fits_dir')
    ap.add_argument('-o', '--out', default=None)
    ap.add_argument('-n', type=int, default=12, help='best frames to write (default 12)')
    ap.add_argument('-k', type=int, default=8, help='frames to stack (default 8)')
    ap.add_argument('--crop', type=int, default=128, help='crop size in pixels (default 128)')
    ap.add_argument('--scale', type=int, default=8, help='PNG enlargement (default 8)')
    ap.add_argument('--view', type=int, default=48, help='centre of the crop shown in the PNGs, px (default 48)')
    ap.add_argument('--window', type=float, default=2.0,
                    help='stack only usable frames within this many seconds of the best (the ISS turns; default 2)')
    ap.add_argument('--max-sat', type=int, default=20, help='saturated pixels before a frame is rejected (default 20)')
    a = ap.parse_args()

    files = sorted(glob.glob(os.path.join(a.fits_dir, '*.fits')) + glob.glob(os.path.join(a.fits_dir, '*.fit')))
    if not files:
        sys.exit(f'no FITS files in {a.fits_dir}')
    out = a.out or os.path.join(a.fits_dir, 'iss_review')
    os.makedirs(out, exist_ok=True)

    rows, crops = [], {}
    for i, f in enumerate(files):
        try:
            hdr, d = read_fits(f)
        except Exception as e:
            print(f'skip {os.path.basename(f)}: {e}')
            continue
        t = find_target(d, a.crop)
        name = os.path.basename(f)
        if t is None:
            rows.append(dict(file=name, time=hdr.get('DATE-OBS', ''), exp_ms='', x='', y='', flux=0, area=0,
                             peak=0, nsat='', snr=0, sharp=0, score=0, note='no target'))
            continue
        cx, cy, flux, area, nsat, c, noise = t
        sh = sharpness(c)
        snr = c.max() / max(noise, 1)
        # sharp and bright enough to show structure; clipped frames rejected
        score = 0.0 if nsat > a.max_sat else sh * min(snr / 50.0, 1.0)
        exp = hdr.get('EXPTIME', '')
        rows.append(dict(file=name, time=hdr.get('DATE-OBS', ''), exp_ms=f'{float(exp) * 1000:.2f}' if exp else '',
                         x=f'{cx:.1f}', y=f'{cy:.1f}', flux=f'{flux:.0f}', area=area, peak=f'{c.max():.0f}',
                         nsat=nsat, snr=f'{snr:.0f}', sharp=f'{sh:.4f}', score=score,
                         note='saturated' if nsat > a.max_sat else ''))
        crops[name] = c
        if (i + 1) % 25 == 0:
            print(f'{i + 1}/{len(files)}')

    rows.sort(key=lambda r: -float(r['score']))
    with open(os.path.join(out, 'frames.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow({**r, 'score': f"{float(r['score']):.4f}"})

    best = [r for r in rows if float(r['score']) > 0][:a.n]
    if not best:
        sys.exit(f'no usable frames (all saturated or no target): see {out}/frames.csv')
    print(f'\n{"rank":>4} {"file":<24} {"time":<14} {"exp ms":>7} {"snr":>5} {"sat":>4} {"sharp":>7}')
    tiles = []
    for k, r in enumerate(best):
        print(f'{k + 1:>4} {r["file"]:<24} {r["time"][11:23]:<14} {r["exp_ms"]:>7} {r["snr"]:>5} {r["nsat"]:>4} {r["sharp"]:>7}')
        img = stretch(crops[r['file']], a.scale, view=a.view)
        write_png(os.path.join(out, f'best_{k + 1:02d}_{os.path.splitext(r["file"])[0]}.png'), img)
        tiles.append(img)
    gap = np.zeros((tiles[0].shape[0], 4), dtype=np.uint8)
    write_png(os.path.join(out, 'contact.png'), np.hstack(sum([[t, gap] for t in tiles], [])[:-1]))

    # stack: the best frame and the next best usable ones taken within --window s of it (the ISS's aspect changes
    # over a pass: frames 30 s apart smeared into a blob), each normalised by its flux (exposures differ), aligned
    def secs(r):
        t = r['time'][11:]
        return int(t[0:2]) * 3600 + int(t[3:5]) * 60 + float(t[6:]) if t else None
    t0 = secs(best[0])
    near = [r for r in rows if float(r['score']) > 0 and secs(r) is not None and abs(secs(r) - t0) <= a.window]
    group = near[:a.k]
    k = len(group)
    print(f'\nstacking {k} frames within {a.window:g} s of {best[0]["file"]}: ' + ', '.join(r['file'] for r in group))
    ref = crops[group[0]['file']] / max(crops[group[0]['file']].sum(), 1)
    acc = ref.copy()
    for r in group[1:]:
        img = crops[r['file']] / max(crops[r['file']].sum(), 1)
        dy, dx = register(ref, img)
        acc += ndimage.shift(img, (dy, dx), order=3, mode='constant')
    acc /= k
    write_png(os.path.join(out, f'stack_top{k}.png'), stretch(acc, a.scale, view=a.view))
    np.save(os.path.join(out, f'stack_top{k}.npy'), acc)
    print(f'\nwrote {len(best)} crops, contact.png and stack_top{k}.png to {out}')


if __name__ == '__main__':
    main()
