# General Final Release Checklist
- [X] Check Driver package vulnerabilities
  - [ ] uv audit
  - [ ] uv pip list
  - [ ] uv pip show urllib3
  - [ ] uv tree --invert --package urllib3 
  - [ ] uv tree --group notebooks               # see pyproject.toml [dependency-groups]
  - [ ] uv add "urllib3==2.7.0" 
  - [ ] uv lock --upgrade-package certifi
- [X] Check Pilot package vulnerabilities
  - [ ] npm outdated           Apply the updates; npm update; npm run build
  - [ ] npm audit --omit=dev   Apply the updates: npm audit fix
  - [ ] npm list --depth=0
  - [ ] npm install axios@^1.13.5
  - [ ] npm list axios
  - [ ] Upgrade Node on win11 by downloading installer from https://nodejs.org/en/download
- [X] Check GitHub open issues
  - [ ] No CodeQL Security or Quality issues
  - [ ] No Malware or Vulnerability issuesW
  - [ ] No AI findings that have not been addressed
  - [ ] Confirmed any open GitHub issues are acceptable for releaseW
- [X] Final Changes - git checkout dev2_2, git pull origin dev2_2
  - [ ] Check version # in zensical.toml, release-notes-vX.X.X.md, shy.py, install-win.md, AboutPage.vue, package.json
  - [ ] Check download links in release-notes-vX.X.X.md
  - [ ] Build Pilot for release
  - [ ] Confirm all Alpaca ConformU tests pass
  - [ ] Confirm all Alpaca Driver unit tests pass
  - [ ] Confirm all Alpaca Pilot unit tests pass
- [ ] Create Branch - releases/2_2_0 based on dev2_2
- [ ] Merge into main - git checkout main, git pull origin main, git merge releases/2_2_0, git push origin main
- [ ] Draft Github New Release and Tag - on main branch
  - [ ] Release Title: Alpaca Benro Polaris Driver v2.2.0
  - [ ] Release Notes: Refer to https://ogecko.github.io/alpaca-benro-polaris/v2.2/release-notes-v2.2.0/
  - [ ] Set as latest release
- [ ] Announce on Kickstarter, Facebook, Discord
- [ ] Create new Dev Branch - dev2_3 based on dev2_2

# Alpaca Driver v2.2 Development Todo List
- [X] RPi - Update setup.sh for Raspberry Pi to use UV rather than pip and refresh to latset trixy distro
- [X] Win - Create setup.bat for Windows and move to UV
- [X] On Screen Keyboard - create Win issue
- [X] Create youtube videos for v2.2 content
    - [X] Create video on Win11 install and connect
    - [X] Create video on dashboard and motion changes
    - [X] Create video on Galactric Panorama Workflow
    - [X] Create video on improving pointing, tracking, guiding performance
    - [X] Create video on Pi install and connect

# Candidate minor enhancements for the Catalog
- [ ] Ability to switch catalogs from settings
- [ ] Add images of each catalog target and add a details page for each target
- [ ] Fix J2000 co-ordinate display of 60" for Running chicken RA: +11ʰ38ᵐ60.0ˢ   |   Dec: -63°11′60.0″ 
- [ ] Explore whether sky position drifts with given raw motor angle orientation over a long session. Does sync history need time/drift correction

<br>
<br>

# Future Development Exploration

## 1. Extend Client App support beyond Nina, CCDCiel and Stellarium
Consider supporting
* LX200 Protocol - for non Alpaca Clients eg all three Apps below suppport LX200.
* PINS: Pi N Stars - a modular astrophotography suite for Linux, designed to simplify and streamline image acquisition. It is based on the N.I.N.A. project, with modifications and improvements for Linux compatibility.
* ASIAir -  the smart WiFi controller that fits in your pocket. Use your smartphone for infinite possibilities. Perfect for beginners and experts alike.
* StellaVita - an intelligent astrophotography controller that seamlessly manages cameras, mounts, focusers, filter wheels, and more

## 2. Extend Driver support neyond Polaris mounts (eg OnStepX, LX200)

**Goal:** Refactor the driver architecture to support multi-protocol mount communication, moving beyond the current Polaris-only implementation.

The initial phase will focus on implementing the extended Meade LX200 protocol over USB, Bluetooth, and Wi-Fi. This will establish native support for the SAL-33 (an OnStepX-based harmonic mount). As part of this refactor, the closed-source OnStepX ASCOM driver will be replaced with a pure, cross-platform Alpaca driver.

**Benefits:** Universal Mount Compatibility. Enables Alpaca Pilot to control a broad range of mounts that support the extended LX200-compatible harmonic mounts (e.g., SAL-33, WD-20E, FG-17, AM5N, and others). 


## 3. Plate-Solving on the Raspberry Pi Zero 2W

**Goal:** Retrieve an image directly from the Benro Polaris's own camera (over the existing BLE/Wifi protocol already used for FILE/STORAGE queries in `polaris.py`), plate-solve it locally on the Pi Zero 2W, and feed the result into the Driver's existing "Plate Solved/ASCOM" sync/correction pipeline in `control.py` (see `driver/control.py:1873`). End state: on-demand and periodic plate-solve/sync entirely on-Pi, no laptop, NINA, or ASTAP required for basic pointing refinement.

**Benefits:** Accurate GOTO centering and drift-free tracking straight out of the Polaris itself — no laptop, NINA, or ASTAP required for a fully self-contained rig.

### Phase 0 — Risk Reduction Prototypes
- Image retrieval: extend the existing FILE (`771`) / STORAGE (`775`) handling in `polaris.py` (currently only logged, not downloaded) into an actual file transfer. Prototype standalone, measure latency and resolution of a still pulled from the Polaris.
- Solve engine choice: evaluate tetra3 (Apache-2.0, pure Python) vs cedar-solve/cedar-detect (faster, but cedar-detect is FSL-licensed) against our licensing/distribution needs. Also weigh a portable core (e.g. Rust, compiled to native arm64 for the Pi and to WASM for the browser) so the same solver can run in Alpaca Pilot. See item 6, Plate-Solving Synergy. Decide before deeper integration.
- Solve database: build a star-pattern database sized to typical cameras used with the Polaris (a one-time generation step). Generate it from the same merged Gaia/Hipparcos/Pilot star catalog as the item 6 Sky Map, so the map and the solver share one reference catalog. Confirm database file size and solve accuracy on real sample images, not synthetic ones. Explore whether ASTAP databases could be used.
- On-device performance: run centroid-extraction + solve as a standalone script directly on a Pi Zero 2W (not a dev machine) to get real timing/memory numbers. Target: comparable to or better than cedar-solve's published ~200ms Pi Zero 2 benchmark.
- Concurrency check: run the solve prototype alongside the live `polaris-driver` service and confirm combined memory stays within the Pi Zero 2W's ~416MB usable budget (see the `top` benchmark already in `docs/install-pi.md`).

### Phase 1 — Standalone CLI Prototype
Build a one-off utility (alongside existing scripts in `utility/`) that: fetches the most recent Polaris JPG, extracts star centroids, plate-solves, and prints RA/Dec/rotation. Compare against the Driver's own QUEST-modeled pointing for the same moment. No Driver integration yet — this phase only proves the algorithm and timing on real hardware.

### Phase 2 — Driver Integration (On-Demand)
Wire the standalone solver into the Driver process. Add a way to trigger a solve on demand (e.g. an Alpaca Pilot "Solve Now" button or a small REST endpoint) that fetches an image, solves it, and feeds the result into the same code path `control.py` already uses for external Plate-Solve/Sync requests — so the rest of the QUEST/PEC pipeline needs no changes.

### Phase 3 — Closed-Loop Automation
Replace the manual "Solve and Sync every 2–5 minutes" NINA workflow (see `docs/use-sync-guiding.md`) with a Driver-internal periodic solve loop, so hardware-free drift correction works even with no client software connected at all.

### Phase 4 — Hardening & Docs
Field-test across a full session, handle solve failures (clouds, filters, poor focus) gracefully without disturbing tracking/PEC, then document setup and expected performance in `docs/`.

## 4. Alpaca Camera Support for the Driver

**Goal:** Expose the Benro Polaris's own onboard camera as a standard ASCOM Alpaca `ICameraV3` device within the Driver, alongside the existing Telescope/Rotator devices — driven by the currently-unused camera protocol already visible in `polaris.py` (the `_polaris_mode` mode switch — Photo/Pano/Timelapse/HDR/Astro/Video — and the FILE (`771`)/STORAGE (`775`) responses). This gives any Alpaca-aware client (NINA, CCDciel) a standard way to capture/download images straight from the Polaris without its native app, and gives the Plate-Solving goal above a real image source instead of ad-hoc retrieval.

**Benefits:** No USB tether cable to the camera. Capture wirelessly straight from the Polaris through a standard Alpaca camera, usable by NINA/CCDciel and by our own Alpaca Pilot.

### Phase 0 — Risk Reduction Prototypes
- Reverse-engineer/confirm the full capture sequence (mode switch → trigger exposure → poll for FILE ready → retrieve) standalone, outside the Alpaca layer.
- Determine how much exposure control the protocol actually exposes (duration, ISO/gain) versus what's fixed by the Polaris app's own settings — this bounds how much of `ICameraV3` can realistically be implemented.
- Measure image transfer size/latency against Alpaca's expected `ImageReady`-polling timing model, and confirm it's workable on the Pi Zero 2W's storage/memory.
- Assess whether the "Video" mode can back a lightweight preview/live-view capability distinct from full-resolution stills.

### Phase 1 — Minimal Read-Only Camera Device
Implement the bare-minimum `ICameraV3` surface (Connected, CameraState, StartExposure via the existing mode/trigger sequence, ImageReady, ImageArray) — enough to pass ConformU and complete a basic NINA/CCDciel connection test.

### Phase 2 — Exposure Controls & Metadata
Add Gain/ISO and exposure-duration controls where the protocol supports them, plus correct image metadata (bit depth, Bayer pattern if RAW) so downstream apps display/debayer correctly.

### Phase 3 — Converge with Plate-Solving Goal
Swap the ad-hoc image retrieval in the Plate-Solving goal's Phase 1 prototype over to this Camera device's exposure/`ImageArray` path, so the two goals share one retrieval implementation instead of duplicating it.

### Phase 4 — Live View / Streaming (Stretch)
Investigate whether the protocol's video-streaming mode can back a lightweight live-view or MJPEG-style framing feed.

### Phase 5 — Docs & ConformU Validation
Add Camera ConformU checks alongside the existing Telescope/Rotator checks already run in the `# General Final Release Checklist`, and document supported features/limitations.

## 5. PHD2 on the Raspberry Pi Zero 2W

**Goal:** Run PHD2 itself on the Pi Zero 2W, using a USB-attached guide scope/camera for pulse-guiding, and have it drive the Driver's existing ASCOM Alpaca `ITelescopeV3.PulseGuide` interface — eliminating the Windows/Mac Mini-PC currently required for the "Pulse Guiding" workflow in `docs/use-pulse-guiding.md`. The main imaging camera stays on the existing Polaris/Alpaca path; only the guiding loop moves onto the Pi.

**Benefits:** No laptop or Mini-PC needed for autoguiding — a smaller, cheaper, fully self-contained rig with the same long-exposure tracking benefits guiding already provides.

### Phase 0 — Risk Reduction Prototypes
- Build PHD2 from source for our actual Debian Trixie arm64 image and confirm it runs at all (compiling on-device may be too slow/memory-heavy for the Zero 2W — test whether cross-compiling on a Pi 4 or dev machine is needed instead).
- USB power budget: the Zero 2W's single micro-USB OTG port already carries the TPLink Wifi adapter (per `docs/install-pi.md`). Prototype a *powered* USB hub carrying both the Wifi adapter and a guide camera; watch `dmesg`/`lsusb` for brownout disconnects under sustained use.
- Guide camera capture: validate the specific guide camera model captures reliably on this OS/arch (native SDK or INDI driver) completely independent of PHD2 first.
- Mount bridge: PHD2 on Linux has no ASCOM (Windows-only) and no native Alpaca chooser — it expects INDI for mount control. Prototype a minimal INDI "telescope" device that only implements guide-pulse properties (`TELESCOPE_TIMED_GUIDE_NS/WE`) and forwards them to the Driver's existing Alpaca `PulseGuide` endpoint. Validate with a generic INDI test client before involving PHD2.
- Headless operation: confirm PHD2 runs under Xvfb on the Lite (no-desktop) OS image, remains reachable over its Server API (TCP 4400), and can be viewed/controlled remotely via VNC for the one-time setup steps.

### Phase 1 — Guide Camera Standalone on the Pi
Get PHD2 + the guide camera looping exposures on the Pi with no mount connected yet. Validate exposure timing and image quality over VNC, matching the manual focus/rotate/align workflow in `docs/use-pulse-guiding.md` §3.2.

### Phase 2 — INDI↔Alpaca Bridge in Isolation
Validate the bridge alone: send synthetic guide pulses through it and confirm the Driver's PID loop reacts the same way it does today via the Windows/ASCOM path. No PHD2 involved yet — isolates bridge correctness from PHD2/camera behavior.

### Phase 3 — End-to-End Pulse Guiding on the Pi
Connect PHD2 → bridge → Driver end-to-end on the Pi. Perform calibration per the existing `docs/use-pulse-guiding.md` Calibration workflow via VNC (one-time), then validate guiding accuracy against the documented baseline (~1.5–3.0 arcsec RMS).

### Phase 4 — Headless Field Operation
Package the bridge (and Xvfb) as systemd services alongside `polaris-driver.service`, so a normal session needs VNC only for the one-off setup/calibration steps, not for ongoing guiding. Test an unattended multi-hour session.

### Phase 5 — Docs & Hardware Guidance
Document the required powered USB hub, tested guide camera models, and setup workflow in `docs/install-minipc.md` / `docs/use-pulse-guiding.md` / `docs/install-pi.md`.


## 6. UX Rationalisation
### Connect
### Dashboard
* Multiple Views of sky map     - Main Camera, Guide Camera, Whole Sky Camera, Mount Camera, Target
* Layers in a View
  * Atlas (catalog)             - Oriented on sky map (Overlay Labels | Stars | Constellations | Horizon line/pano | DSO | Reticle | Grids)
  * Live (current boresight)    - Oriented on sky map (Overlay Outline | mount stats | Camera preview )
  * Replay (captured image(s))  - Oriented on sky map (Overlay Outline | image stats | Captured image )
  * Background                  - Space Background
* UX
  * Clicking on a target selects and provides more info and actions (center/zoom on target, goto target, sync target, add to sequence/pano)
  * Can pan/zoom freely based on current Reference framework for up/down and left/right and rotate; may be limited based on View Context
  * Mobile first (capable in very limited screen real estate, but uses wider screen if avail)

* Modes ? 
  * Preview (quick capture, not saved) 
  * Focus (manual or auto) 
  * Alignment (manual, auto MPA seq) 
  * Atlas (move target red, blue current, search, goto,sync,stop) 
  * Guiding (focus, align w/main, exposure/gain, capture, select guide star, calib, guide start, aggr)
  * Folders (navigate, open, delete, goto solved image RA/Dec/PA)
  * Autorun config (target name, Light|D|B|F, meridian flip, Interval, Repeat, Filter, end sequ, estimated duration, start/pause/stop)
  * Live 
  * Plan 
  * Video 


* Timeline - Guiding History | Star Detection History | Image History | Catalog Search | Focus Run | Alignment Run
* Mount Status - Radial Dials, Control Status
* Capture Status - Progress

* Unified Omnibar - Search, Filters, Coordinates, Natural Language, Predictive Typeahead
* Split-Pane-Results - Hover (pointer to object), Selection Transition (gently pans/scales map)

* Exposure Control - Shutter, F-stop, ISO/Gain, WB, EV, Bin, Cooler, Filter
* Capture Control- Capture/Sequence, Start, Stop, Loop, Progress 
* Target Control - Catalog, Search, Panel | Sync | Goto | Target
* Mount Control - N | S | W | E | Speed | Track | Home | Park | Stop
* Focus Control - Calibrate | In | Out 
* Guide Control - Calibrate | RA Aggr | Dec Aggr | PEC | MAC 

* UX Principles
  * Prioritize Essential Information — Show the most critical data upfront; everything else is secondary.
  * Design for Consistency — Predictable layouts help users act quickly under stress.
  * Reduce Cognitive Load — Simple commands, chunked tasks, and progressive disclosure keep interfaces usable.
  * Test Under Stress — Simulations with real users in realistic conditions are essential.
  * Error Prevention Over Error Recovery — Safeguards, confirmation prompts, and redundancy prevent catastrophic mistakes.
  * Design for Context — Interfaces must fit their environment and the task trying to be achieved.

### Setup
* filename - camera, filter, data, 


## 7. Sky Map

**Goal:** A GPU-rendered, star-accurate sky map inside Alpaca Pilot that serves as the common visual backdrop for the Atlas / Live / Replay views sketched in item 7. It shows the sky exactly as the mount and camera see it: current pointing, target pointing, the camera frame rolled to its true orientation, and live or captured images laid on top of a real star field. The view moves smoothly and with momentum in whichever Pilot reference frame is active (Topocentric, Equatorial or Galactic).

**Benefits:** Framing, target selection and checking pointing all happen in one place, with no Stellarium or NINA framing assistant needed. A captured image can be checked against the real sky straight away, and the map gives the Plate-Solving (item 1) and Camera (item 2) goals somewhere to show their results.

### Requirements

**Data**
- Star catalog complete to about **mag 11**, with a real colour for each star. Built by merging the existing Pilot catalog (named stars, `C1 = 3`) with Gaia DR3. Gaia supplies faint-star completeness and BP–RP colour. Pilot, Hipparcos or the Yale BSC supply the brightest stars (Gaia saturates or leaves gaps below about G ≈ 3) and common names.
- The star field is fixed in the equatorial (ICRS/J2000) frame. Stars never move in the data. Only the view changes.
- DSOs come from the existing Pilot catalog (`catalog_*.json`: position, size `Sz`, type `C1`/`C2`, rating `Rt`), so the map and the Catalog page always agree.
- Constellation stick figures and IAU constellation boundaries.
- The star data is also the reference catalog for plate-solving (item 1): one build pipeline and one source of truth for both drawing and solving.

**Plate-Solving**
- Solve an image in the browser while it is being viewed (Replay, captured images, Live Preview), so it is placed on the map by its real position without loading the Pi.
- The same solver and database also run on the Pi for item 1's closed-loop sync when no client is connected.
- Positions are correct for the date shown (precession/nutation, proper motion to epoch). For Replay, that is the image's capture time.

**View / Camera**
- The view is fully set by **orientation + field of view**. It can be driven by the user, the mount, or an animation.
- Direct control of Zoom (FOV), plus the three axes of the active Pilot reference frame (`ui.coordFrame`):
  - Topocentric: Az / Alt / Roll
  - Equatorial: RA / Dec / PA
  - Galactic: l / b / GPA
- Pointer, touch (pinch/rotate) and keyboard input go through the existing `useKeyMap` / `useActionRegistry`.
- Motion has momentum and inertia (fling, then glide to a stop) and stays smooth at 60 fps. It should feel at least as good as color-sense, but built on a modern, frame-rate-independent approach.
- Animated transitions to: current mount pointing, target pointing, a captured image's centre/PA/FOV, and a selected object centred on screen. Transitions take the shortest rotation and zoom out and back in over long distances.
- Optional follow modes: lock to mount pointing, lock to target, or free.
- Zoom range: from a whole-sky view (≥ 120° FOV) down to about a 0.5° camera field without visible distortion or loss of precision.

**Overlays** (each can be switched on/off; drawn in this order)
1. Live Preview: the current camera frame, placed and rotated on the sky.
2. Captured Image(s): past frames placed by their plate-solve (or by mount pointing if unsolved).
3. Stars: colour from BP–RP; brightness and size from magnitude through a realistic PSF (e.g. Moffat) that matches camera seeing and pixel scale when zoomed in.
4. Constellation lines (and optionally boundaries).
5. DSOs: markers or ellipses scaled to `Sz`, styled by type.
6. Target reticle and Current Mount reticle: the camera sensor rectangle (from sensor size and focal length) rolled to the mount/rotator orientation.
7. Grids: Topocentric (Alt/Az with horizon), Equatorial (RA/Dec) and Galactic (l/b), each labelled.
8. Labels: the top N stars, constellations and DSOs in view, ranked by brightness or rating, with no overlapping labels.
- Tap or click selects the nearest object, which opens its details and allows Goto / Target / Centre.

**Non-functional**
- Runs on the devices people use for Pilot (Windows/Mac browsers, iPad, Android tablets and phones) at 60 fps.
- The Pi Zero 2W only serves static files. All computation happens in the browser.
- The first view loads fast: bright stars appear immediately. Fainter stars stream in for the region in view first, then the surroundings, then along the direction of motion.

### Potential Architecture

**Rendering engine**
- Use three.js `WebGPURenderer` with TSL shaders. It falls back to WebGL2 automatically, which covers older iOS and Firefox devices. Use your own shaders and your own camera controller rather than `OrbitControls` or the built-in perspective projection. Raw WebGPU is the alternative if three.js gets in the way, but you lose the fallback.
- Custom projection in the vertex shader: gnomonic at narrow FOV (matches camera images exactly), stereographic at wide FOV (a plain perspective camera breaks down past about 120°), blended between the two.
- The vertex shader does all per-star work. Star vectors are never rotated on the CPU. Each frame the CPU composes **one** 3×3 matrix and uploads it as a uniform, working in float64 because the angles involved (LST, precession) are large:
  - precession/nutation (J2000 → date)
  - the frame rotation (topocentric/galactic)
  - `q_view`
- Proper motion is baked in at build time.
- Annual aberration (up to about 20″) is not a rotation. The shader applies it cheaply per star as `normalize(v + β)`, with `β` (Earth velocity / c) passed as a uniform.
- Precision: float32 on the GPU is fine. Near 1.0 it resolves about 0.025″, while a 0.5° FOV on a 2000 px canvas is about 0.9″/px. The real limit is how compactly stars are *stored* (see tile-relative encoding below), not the rotation.

**Star data pipeline (build time, in `utility/`)**
- A Python script queries Gaia DR3 (`G < 11`) over TAP and cross-matches Hipparcos via `hipparcos2_best_neighbour`. It adds bright stars from Pilot, Hipparcos or BSC, propagates proper motion to about J2026, and converts BP–RP to Teff and then to linear sRGB.
- Output is HEALPix binary tiles (e.g. nside 16–32, about 3.7°–1.8° per tile), layered by magnitude (≤ 6 all-sky, then 6–8, 8–10, 10–11 per tile).
- Tile-relative encoding: each star is stored as int16 (u, v) offsets in its tile's tangent plane, about 0.1–0.2″ resolution, plus a uint8 magnitude and a uint8 colour index, for 6 bytes per star. The tile centre is a per-tile uniform or a storage-buffer entry, and the shader rebuilds the unit vector. Avoid 2×16-bit oct-encoding of the whole sphere: it resolves only about 10″, which is visible at a 0.5° FOV.
- About 1–1.5M stars comes to roughly 6–10 MB in total, served as static files from `pilot/public/`.

**Streaming (view first)**
- The ≤ 6 mag all-sky layer (about 5k–9k stars, under 60 KB) loads first, so the map is never empty.
- Deeper layers load per tile, only for tiles that intersect the view (a cheap CPU test over a few thousand tiles). The magnitude limit rises as FOV shrinks, and for each tile brighter layers load before fainter ones.
- Load order: nearest the view centre first, then a margin ring, then tiles ahead of the current angular velocity.
- Transitions: at the start of an animated move, prefetch the destination tiles. The flight time hides the download.
- On the GPU, tiles are sub-allocated into one large storage-buffer pool with LRU eviction. Stars are drawn with one instanced (or indirect) draw per visible tile-layer, and tiles outside the view are culled on the CPU before drawing.
- The hinted plate-solver reads the same loaded tiles.

**Stars in the shader**
- Each star is an instanced quad, since hardware points are limited to 1 px in WebGPU. Quad size comes from magnitude and FOV.
- The fragment shader draws a Moffat or Gaussian profile with flux ∝ 10^(-0.4·m), accumulated additively into an HDR (float16) target and then tone-mapped. This conserves energy, so bright stars bloom naturally and faint ones fade in smoothly as you zoom. PSF FWHM is taken from the current camera pixel scale and seeing, so the map looks like the real image.

**View model and controls**
- The single source of truth is a quaternion `q_view` (ICRS → camera) plus `fov`. Frame-specific controls are applied in the active frame and converted back:
  - Equatorial is the identity frame.
  - Galactic uses a fixed rotation matrix.
  - Topocentric uses a matrix that changes with time (LST + site latitude, from `status`/`config`). This is why the view recomputes every frame while the star buffer never changes.
- Roll/PA/GPA is measured from the active frame's "up" (zenith, NCP, NGP). Az/Alt, RA/Dec, l/b and roll are always derived from `q_view` for display, never stored separately, which avoids gimbal lock at the poles and zenith.
- Motion comes from critically-damped springs on angular velocity and log(fov), stepped by `requestAnimationFrame` with real dt. On release, pointer velocity (smoothed over the last ~100 ms) becomes angular momentum with exponential decay. Honour `prefers-reduced-motion`.
- Transitions: slerp the orientation while zoom follows a smooth zoom-and-pan path (van Wijk & Nuij), so long moves zoom out, travel, then zoom back in. Duration scales with angular distance. Any user input interrupts an animation and carries its velocity into free motion.

**Overlays**
- Grids: a procedural full-screen fragment pass that works out each pixel's coordinates in the chosen frame and draws anti-aliased lines, with line spacing adapting to FOV. This is cheap and needs no geometry.
- Constellations: HIP-indexed line pairs (e.g. Stellarium's modern sky culture; check the licence) resolved against the star buffer at build time, drawn as instanced screen-space-width line segments. Boundaries come from the IAU/Davenport vertex list.
- Images: a quad per image, defined by its WCS (centre, PA, pixel scale, size). The fragment shader un-projects gnomonically, so an image lines up exactly with the stars at any view projection. Live Preview is the same thing with a streaming texture.
- Reticles: the sensor rectangle as four great-circle arcs about the pointing, rolled by PA or rotator angle, with a crosshair. Blue for current and red for target, matching the colours in item 7.
- Labels and picking: done on the CPU with a HEALPix spatial index over bright stars, DSOs and constellation centroids. Each frame, cull to the view, rank, take the top N and do greedy collision layout. Draw into a DOM or Canvas2D layer positioned from the projected coordinates. With a few dozen labels, this is simpler and sharper than SDF text on the GPU. Picking uses the same index (nearest in angle), so no GPU picking pass is needed.

**Plate-Solving Synergy**
- **Hinted solving first.** We nearly always know the rough pointing (mount/QUEST model, typically within a degree or so), the pixel scale and the roll (camera config and rotator). That turns solving into local matching:
  1. Take catalog stars from the HEALPix tiles around the hint. The Sky Map has usually loaded these already.
  2. Project them gnomonically at the known scale.
  3. Match them to detected centroids with triangle/quad hashing and a small search over roll and offset.
  4. Least-squares fit a WCS (centre, PA, scale, optional SIP distortion), then verify.

  This needs only the render catalog, not a pattern database. It is fast in plain TS/WASM and on the Pi.
- **Blind fallback.** When there is no hint, or the hint is wrong (after a sync failure or an unknown image), fall back to a tetra3-style pattern database built by the same `utility/` pipeline from the same stars. Size it to the FOV range of cameras used with the Polaris. The browser downloads it only when a blind solve is first needed and caches it in Cache Storage/IndexedDB.
- **Star detection** (background estimation, peak finding, centroiding) can run as WebGPU compute in the browser, reusing the Sky Map's GPU device. On the Pi it runs natively (numpy or Rust).
- **One portable core.** To avoid keeping a Python solver and a TS solver in step, write the solver once, e.g. in Rust:
  - Built for arm64 as a Python extension (PyO3) for the Driver.
  - Built as WASM, running in a Web Worker, for Pilot.

  The alternatives are:
  - Pure TS in Pilot, with a Python port on the Pi.
  - tetra3 via Pyodide in the browser (large download, slow start).
- **Solution feeds everything.** A browser solve writes its WCS onto the image record (Replay placement) and can optionally be sent to the Driver as a Sync through the same path as external ASCOM plate-solve syncs (`control.py`). The browser then becomes a solver for item 1 before the on-Pi solver exists.
- **Map as test harness.** The PSF star renderer can generate synthetic frames with known WCS, noise and seeing for solver unit tests. Real-image validation (item 1, Phase 0) still applies.

**Pilot integration**
- `SkyMap.vue` component plus a `skymap` Pinia store holding view state, layer toggles, selection and follow mode.
- Reads `status` (pointing, `siderealtime`, `gpv`), `config` (site, sensor/focal length), `catalog` (DSOs) and `ui.coordFrame`.
- Emits Goto / Target / Sync through the existing device actions.
- Solar-system bodies (item 7's "Orbit") are computed once per frame on the CPU and injected as a small dynamic buffer.

**Out of scope / stretch**
- HiPS or TOAST survey imagery (DSS/Mellinger) as a background layer.
- Atmospheric refraction and extinction.
- Ground/horizon panorama.
- Volumetric DSO rendering.

### Phase 0 — Risk Reduction Prototypes
- Device check: WebGPU vs WebGL2-fallback performance for about 1M instanced stars on the slowest target tablet or phone.
- Data size: build the G < 11 merge once. Measure tile sizes, completeness against Pilot's named stars, and how good the colours are.
- Controller feel: a standalone prototype of the quaternion + spring + momentum controller with transitions, compared side by side against color-sense before any overlays are built.
- Precision: confirm arcsecond placement at 0.5° FOV against a known plate-solved image.
- Hinted solve: a TS/WASM prototype that solves a real Polaris/NINA frame in the browser from the mag ≤ 11 tiles given a 2° pointing hint. Measure time on a phone, and compare its WCS with ASTAP.

### Phase 1 — Star Field + Controller
Tiled star loading, PSF rendering, custom projection, and the full controller in all three reference frames.

### Phase 2 — Pointing Overlays
Grids, current and target reticles, follow modes, and animated transitions to mount/target.

### Phase 3 — Catalog Overlays
Constellations, DSOs, top-N labels, and tap-to-select wired to Goto/Target.

### Phase 4 — Image Overlays
Captured images placed by WCS and Live Preview, solved in the browser by the hinted solver (blind fallback later). Shares the solver core with item 1. Depends on item 2 (camera) for a live source; can use NINA/ASTAP images in the meantime.

### Phase 5 — Dashboard Integration
Embed as the Atlas / Live / Replay backdrop from item 7. Replay renders the sky at the capture time.

### Open Questions
- The draft said "mag -11". This plan assumes the intended faint limit is **+11**, since the brightest star (Sirius) is about −1.5. Confirm, and decide whether 11 is still right on phones given the download size.
- Should the Topocentric view draw a horizon or ground, and apply refraction near the horizon?
- Where does the image WCS come from before the solver lands: mount pointing plus rotator only, or imported solved FITS?
- Is a Rust toolchain acceptable in the build (Pi arm64 wheels plus WASM), or should the solver stay pure TS + Python?
- Is hinted-only solving enough, or is blind solving needed from day one? This decides whether the pattern database is needed early.



## 8. INDI Support for the Driver

**Goal:** Expose the Driver's existing Telescope/Rotator (and, once far enough along, Camera) control as a proper INDI device, so the broader Linux astronomy ecosystem (KStars/Ekos, INDI-based CCDciel, PHD2-on-Linux) can drive the Benro Polaris the same way Windows users do today via ASCOM/Alpaca — one reusable driver instead of a bespoke bridge per INDI client. This generalizes (and can share prototype work with) the narrow guide-pulse-only INDI bridge sketched under the PHD2 goal above.

**Benefits:** Opens the Benro Polaris up to the whole Linux/KStars-Ekos astronomy community, not just Windows/NINA users, with no per-app bridge required.

### Phase 0 — Risk Reduction Prototypes
- Survey INDI driver implementation options (native C++ vs a Python INDI framework) and pick one that sits naturally alongside the Driver's existing asyncio Python codebase, confirming it's mature/performant enough for real-time pulse-guide timing.
- Prototype the narrowest possible INDI device — telescope, slew + guide-pulse only — forwarding to the Driver's existing Alpaca endpoints, and validate it against a real INDI client (`indi_getprops`, a minimal Ekos profile). This prototype can double directly as the PHD2 goal's Phase 0 mount bridge rather than being built twice.
- Check how cleanly INDI's coordinate/site-location property model maps onto the Driver's existing topocentric/QUEST model in `control.py`, particularly around the Alt/Az-vs-RA/Dec rotation limitation already noted in `docs/use-nina.md`.
- Confirm licensing/packaging implications of depending on INDI's core libraries.

### Phase 1 — Minimal INDI Telescope Device
Connect/Disconnect, GOTO (RA/Dec), Sync, Abort, Tracking on/off, Pulse-Guide — enough for PHD2-on-Linux and basic Ekos slewing end-to-end.

### Phase 2 — Rotator & Richer Telescope Properties
Add the Rotator device plus park/unpark, site location, and slew-rate properties to match today's Alpaca feature set.

### Phase 3 — Camera Device
Once the Alpaca Camera Support goal above is far enough along, expose the same capability as an INDI Camera device so KStars/Ekos can capture, not just point.

### Phase 4 — Packaging & Docs
Package as a systemd service alongside `polaris-driver.service`, and write INDI/Ekos setup docs mirroring today's `docs/use-nina.md` / `docs/use-ccdciel.md`.

### Phase 5 — Compliance Validation
Validate against INDI's own driver compliance/test tooling (the INDI analogue of ConformU) and add to the release checklist.

## 9. Equipment-Based, Multi-Device Architecture (next: SAL-33)

**Goal:** Refactor the Alpaca Driver and Alpaca Pilot so the Benro Polaris becomes one supported piece of equipment among several, with the MLAstro SAL-33 as the second. The user chooses the equipment they own, and the Alpaca devices, features and Pilot pages they get follow from that equipment. This is the structural work that Goal 2 (LX200/OnStepX protocol support) depends on, and it leaves room for other Alpaca device types (rotators, cameras, switches, focusers) without over-engineering for them now. Placeholder docs for the SAL-33 are in `project/sal-33/` (user manual, forum notes, pin map).

**Benefits:** One driver and one Pilot for several pieces of equipment, so SAL-33 support doesn't mean a fork. Users never configure device types or device numbers: they add "Benro Polaris" or "MLAstro SAL-33" and get the right devices and pages. Similar mounts (WD-20E, FG-17, AM5N) become thin equipment entries over shared OnStepX code. Sets up Goals 4 (Camera) and 8 (INDI) to sit on generic device interfaces rather than Polaris internals.

### Principles
- **User perspective first:** the user's choice of equipment drives everything. The Driver derives which Alpaca devices to expose, with what capabilities and actions; the Pilot shows only the pages and controls that equipment supports.
- **Three layers, no more:** generic Alpaca devices (one per device type), equipment (what the user owns), and shared code under `equipment/` where several need it. No separate transport or framework layers until a second piece of equipment actually needs them.
- **Composition, not subclassing:** the generic Alpaca `Telescope` holds an equipment-supplied implementation of a small interface. There is no `PolarisTelescope(Telescope)` subclass.
- **No behaviour change for Polaris users** until the SAL-33 lands; existing configs, NINA sequences and scripts keep working.

### Current coupling (what has to move)
- `telescope.py`, `rotator.py`, `discovery_alpaca.py` and `main.py` import and hold the `Polaris` object directly; Alpaca endpoint logic calls Polaris methods (`polaris.findHome()`, `polaris.connectionquery()`, etc.).
- Device metadata is Polaris-specific (`Name = 'Alpaca Benro Polaris Telescope'`), and custom Device Actions are all namespaced `Polaris:` (about 78 in `telescope.py`); Pilot calls these by name in `useActionRegistry.ts`, `stores/device.ts`, `stores/status.ts`, `ConnectPage.vue`, `DashboardPage.vue` and the Analyse pages.
- `config.toml` mixes driver-wide settings with Polaris ones (`polaris_ip_address`, `polaris_port`, `polaris_wifi_password`, BLE, motor/PID/Kalman tuning).
- `control*.py`, `speed_controller.py`, `kinematics_mac.py`, `ble_service.py`, `join_wifi.py` and `tracking_restore.py` exist because the Polaris has no closed-loop goto/tracking of its own. An OnStepX mount does its own kinematics, tracking, PEC and meridian flips, so most of this stack does not apply to it.

### Proposed structure
```
driver/
  alpaca/          Alpaca server and plumbing: app_api, app_web, app_socket, discovery,
                   management, config, log, exceptions, shr
    devices/       Generic Alpaca devices, each with the small interface an equipment module implements:
                   telescope.py (ITelescopeV3), rotator.py; later camera.py, switch.py, focuser.py
  equipment/
    polaris/       equipment.py (what it provides), the Polaris session (polaris.py, ble_service,
                   join_wifi), telescope and rotator implementations, control*, speed_controller,
                   kinematics_mac, tracking_restore, Polaris-only actions and settings
    onstepx/       Shared OnStepX code: LX200 extended-command client over TCP, USB serial and
                   Bluetooth, telescope implementation; later focuser/rotator/switch
    sal33/         equipment.py: SAL-33 over onstepx, with its defaults (ports, rates, limits,
                   load chart) and SAL-33-specific Pilot pages
    simulator/     In-process equipment for tests, ConformU and Pilot development
  common/          Equipment-agnostic astronomy: quaternion, kinematics (shared parts), orbitals,
                   catalog, presets, gps_receiver, stellarium/SynScan
```

Each `equipment.py` is a short declaration: display name and manufacturer, the Alpaca devices it provides (e.g. Polaris: telescope + rotator; SAL-33: telescope), capabilities (can park, can pulse guide, does its own tracking, ...), the Device Actions it adds, its connection settings, and the Pilot features to show.

### How the user sees it
- **Driver:** `config.toml` holds a list of `[[equipment]]` (equipment type, name, connection settings). On start-up the Driver creates each piece of equipment and registers its Alpaca devices with stable device numbers. NINA and other clients see ordinary Telescope/Rotator devices.
- **Pilot:** at connect, the Pilot asks the Driver which equipment is configured and what each provides. Connect, Dashboard and Setup show only the matching pages and controls (e.g. BLE pairing and PID/Kalman analysis for a Polaris; firmware, driver currents and limits for a SAL-33). Adding equipment is a Pilot setup step, not a config file edit.
- **Pilot code mirrors the data, not the Python classes:** generic stores per Alpaca device type, plus a feature module per equipment type (`features/polaris/`, `features/sal33/`) that registers its pages and widgets. Status stream messages are tagged by device so one dashboard can show more than one.

### Design decisions to make
- **One build:** one codebase with equipment chosen at runtime from config, not per-equipment builds or branches. Optional dependency groups in `pyproject.toml` (e.g. `[polaris]` pulls in BLE, `[onstepx]` pulls in pyserial) keep a Pi image lean.
- **Several pieces of equipment at once:** the model allows it (Alpaca supports `/api/v1/telescope/0`, `/1`, ...), but decide whether v3.0 ships one piece of equipment at a time and adds concurrent equipment in v3.x.
- **Interface size:** keep each device interface to what the generic Alpaca device actually calls (goto, sync, abort, tracking and rates, pulse guide, park/home, axis rates, position for the status stream), derived from today's usage rather than designed up front.
- **Connection ownership:** each piece of equipment owns its connection; its Alpaca devices share it. It connects when its first device connects and disconnects after the last.
- **Who controls the motion (outer vs inner loop):** the Driver owns *where to point and how fast* (coordinate frames, orbitals, model corrections, pano, trajectory); the equipment's firmware owns *making the motors do it* where it can (stepping, limits, meridian flips, cable-snag, park/home, pointing memory, pulse-guide timing). For the Polaris the Driver must do both, so the Kalman/PID/speed-controller inner loop stays in `equipment/polaris`. For OnStepX, offer two modes:
    - **Native (default):** OnStepX does goto, sidereal tracking and guiding; the Driver reads positions back and computes all three frames for the dashboard, so the UI matches the Polaris.
    - **Driver-guided:** for orbitals, satellites and other non-sidereal or frame-specific tracking, the Driver computes the trajectory and streams per-axis rate updates; OnStepX keeps stepping smoothly between updates.
    Consistent dashboards need consistent telemetry, not the same control loop. Split today's control code accordingly: frames, orbitals, trajectory planning and alignment corrections move to `common/`; Polaris motor estimation and control stay equipment-specific. Use either OnStepX's pointing model or the Driver's alignment correction, not both.
- **Actions:** generic `Mount:` actions for cross-equipment features (MoveAxis, SlewRelative, Pano, Restart/Stop driver), `Polaris:` for Polaris-only ones, with `Polaris:` aliases for the generic actions kept for one release.
- **Config migration:** move `polaris_*` keys into a Polaris `[[equipment]]` entry, migrating existing `config.toml` files automatically on first run.
- **Rotator:** the Polaris rotator is the astro-head roll axis; a SAL-33 has none, so a Rotator device is registered only when the equipment provides one.

### Phase 0 — Risk Reduction Prototypes
- Write a minimal OnStepX LX200 client outside the driver and drive a real SAL-33 over WiFi (port 9999) and USB: connect, read RA/Dec and status, goto, sync, abort, tracking on/off, pulse guide, park. Confirm the extended commands needed against OnStepX docs and the `SAL_XB1` config (see `project/sal-33/`).
- Check OnStepX's command set for signed, finely adjustable per-axis rates, and measure command latency and position-readback rate over WiFi and USB. On the same night, compare guiding RMS and tracking smoothness for native tracking against Driver-guided rate streaming, to decide where Driver-guided mode is worth offering.
- Map every `Polaris` call made from `telescope.py`, `rotator.py`, `discovery_alpaca.py` and the socket/status stream, to derive the telescope and rotator interfaces from real usage.
- Inventory every `Polaris:` action and every Pilot page/store that uses one, and tag each as generic or Polaris-only.
- Run ConformU against the simulator early, to keep the Alpaca layer honest while it is being moved.

### Phase 1 — Extract the Polaris Equipment (no behaviour change)
Create `alpaca/`, `alpaca/devices/`, `common/` and `equipment/polaris/`, move files, and put the Polaris behind the telescope and rotator interfaces. The generic devices talk only to the interfaces. All existing unit tests, ConformU and Pilot flows must pass unchanged. Add the simulator equipment module.

#### State split for `polaris.py`
Two kinds of state live in different places: what the client asked for (targets, rates, guide rates, connected clients) belongs to the Alpaca device; what the hardware is actually doing (position, slewing, tracking, parked) belongs to the equipment, and devices read it through the interface. Devices never keep their own copy of hardware truth (today's duplicated flags, e.g. `_tracking` vs `_tracking_in_benro`, are where sync bugs come from).

| Home | State from `Polaris.__init__` |
| --- | --- |
| **Driver-wide site and clock** (`common/`, one per Driver, shared by all equipment) | `_sitelatitude`, `_sitelongitude`, `_siteelevation`, `_sitepressure`, `_observer`, `_siderealtime` |
| **`alpaca/devices/telescope.py`** (client-set values and Alpaca bookkeeping) | `_targetrightascension`, `_targetdeclination`, `_trackingrate`, `_rightascensionrate`, `_declinationrate`, `_guideraterightascension`, `_guideratedeclination`, `_slewsettletime`, `_focallength`, `_focalratio`, `_aperturediameter`, `_aperturearea`, `_equatorialsystem`, `_alignmentmode`, `_doesrefraction`, `_connections`, `_supportedactions` (generic plus the equipment's) |
| **`alpaca/devices/rotator.py`** | `_targetpositionangle`, `_rotator_reverse`, and its share of `_connections` |
| **Derived, not stored** | All `_can*` flags, `_axisrates`, `_trackingrates`, `_axis_ASCOM_slewing_rates`: answered from the equipment's capabilities |
| **Shared pointing layer** (`common/`, computed once per piece of equipment, read by telescope, rotator and the Pilot dashboard) | `_rightascension`, `_declination`, `_altitude`, `_azimuth`, `_roll`, `_rotation`, `_parallactic_angle`, `_position_angle`, the `_p_*` predicted values, `_history`, and the alignment corrections `_aim_*`, `_adj_*`, `_adj_sync_*`, `_N_point_alignment_results` |
| **Equipment state, exposed through the interface** | `_connected`, `_connecting`, `_tracking`, `_slewing`, `_gotoing`, `_rotating`, `_atpark`, `_athome`, `_sideofpier`, `_ispulseguiding`, and the completion events `_goto_complete_event`, `_rotate_complete_event`, `_slew_complete_event` |
| **`equipment/polaris/` only** | Comms: `_reader`, `_writer`, `_response_queues`, `_polaris_msg_re`, `_polaris_mode`, `_polaris_L_bracket`, 517/518 message timing, `_reconnect_now`, `_ble`, `_network_*`. Device info: `_battery_*`, `_polaris_*_ver`, `_compassed`, `_aligned`, `_aligning`, `_tracking_in_benro`, `_eq_mode_live`. Motor estimation and control: `_q1`, `_motorQ_state`, `_cameraQ_pv`, `_zeta_*`, `_theta_*`, `_alpha_state`, `_omega_*`, `_lota_meas`, `_kf`, `_pid`, `_speed_v2`, `_motors`, `_cm`, `_sm`, worm test state, `_restore_checked` |

- **Shared pointing layer = consistent dashboard:** the equipment reports only raw position (Alt/Az/roll for the Polaris, axis positions for OnStepX); the shared layer produces all three frames and applies alignment corrections, so every piece of equipment's dashboard looks the same.
- **Polaris rotator** is a thin view onto the same Polaris equipment: it keeps its target and reverse setting and reads roll from it. Equipment without a rotator (SAL-33) simply doesn't provide one.
- **Move it in steps:** Alpaca devices first take ownership of client-set values while reading everything else through a thin wrapper around today's `Polaris`; then move the pointing layer out of `polaris.py`/`control.py` one group at a time, keeping all tests and ConformU green at each step.

### Phase 2 — Equipment in Config and Pilot
Introduce `[[equipment]]` config with migration from today's `config.toml`, equipment declarations, and the endpoint the Pilot reads at connect. Pilot shows pages by equipment, with the Polaris as the only real equipment.

### Phase 3 — SAL-33 Equipment
Implement `equipment/onstepx` (TCP, USB serial and Bluetooth; Bluetooth is Android-only on the mount side) and `equipment/sal33`. Pass ConformU, then test with NINA, PHD2 and Stellarium/SynScan.

### Phase 4 — Pilot Generalisation
Equipment picker in Setup, per-equipment Connect flow (Polaris BLE/hotspot vs SAL-33 WiFi/USB), generic `Mount:` actions with `Polaris:` aliases, and SAL-33 pages (firmware version, driver currents, home/park, slew limits, load chart).

### Phase 5 — Several Pieces of Equipment at Once
Run more than one piece of equipment concurrently (two mounts, or a mount plus a camera or switch), each with its own devices, lifecycle and status. This is the base for Goal 4 (Camera), Goal 8 (INDI) and future switch/focuser support.

### Phase 6 — Docs, Packaging and Release
Per-equipment setup docs (move the SAL-33 placeholder docs from `project/sal-33/` into `docs/`), optional dependency groups, installer and Pi image options, and release checklist updates (ConformU per equipment).

### Project Rename and Launch (v3 release)
Keep one repo and **rename it at the v3 release** (when SAL-33 support ships), rather than cloning into a new `ogecko/alpaca-pilot` project. A rename keeps history, issues, stars, releases and contributors, and GitHub redirects the old repo URL and git remotes. A clone would split issues, releases and stars, and Polaris fixes would need porting between repos.
- [ ] **Docs on a custom domain first:** GitHub Pages does *not* redirect after a repo rename, so `ogecko.github.io/alpaca-benro-polaris/...` links (Kickstarter, Discord, Cloudy Nights, release notes) would break. Move the docs to a custom domain well before the rename so it is invisible to readers.
- [ ] **Never recreate the old repo name** (e.g. to host redirect pages): that permanently cancels GitHub's redirects for git and web links.
- [ ] **Choose the name:** "Alpaca Pilot" is the natural choice (already the app name users see). Check it is free on GitHub, PyPI and Docker Hub and doesn't clash with ASCOM's Alpaca branding.
- [ ] **Keep the Polaris prominent:** "Benro Polaris" remains the strongest search term and user base; organise docs by equipment (Benro Polaris, MLAstro SAL-33) so existing users find their pages first.
- [ ] **Kickstarter:** campaigns can't be renamed; post an update announcing v3, the new name and SAL-33 support, with links to the new docs.
- [ ] **Discord:** optionally rename the server; add per-equipment channels (`#polaris`, `#sal-33`).
- [ ] **Cloudy Nights:** announce in the official SAL-33 thread (MLAstro is active there; this replaces their closed-source ASCOM driver).
- [ ] **Names inside the software:** rename over a release with backwards-compatible aliases, not on rename day: Pi service `polaris-driver.service`, Windows install folder, Docker image names, `ap.local` mDNS name, `Polaris:` actions. Alpaca device names shown in NINA become per equipment under this goal anyway.

### Open Questions
- Final project name (see Project Rename and Launch): "Alpaca Pilot" or another?
- One piece of equipment at a time in v3.0 with concurrent equipment in v3.x, or concurrent from the start?
- Which existing driver-side features (pano, orbital tracking, alignment model, backlash) should be offered on OnStepX equipment, and which defer to the mount firmware? Phase 0's native vs Driver-guided comparison should settle most of this.
