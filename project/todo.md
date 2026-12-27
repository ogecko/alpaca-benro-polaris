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

## GOAL 0 - Product Strategy and Positioning

**Goal:** Make the Alpaca Driver + Pilot the best client for Benro Polaris and OnStepX mounts. It should be clearly better than the mount-vendor apps, and it should complement NINA/PINS rather than compete with them. **The Polaris comes first** (see "Strategy: Polaris first"); OnStepX follows.

### Competitive landscape (reviewed Dec 2026)
| | Mounts | Platforms | Sky map | Strengths | Gaps |
|---|---|---|---|---|---|
| **MLAstro Hub** | MLAstro OnStepX (SAL-33 etc.) | Windows, iOS, Android | Embedded Stellarium Web, enhanced with meridian and mount-limit overlays. Very good. | Polished sky map and dashboard. Vendor-backed. | Thin client to OnStepX. No pointing model, plate solving, camera or image overlay. Web flasher is separate. |
| **TRITON GOTO** | OnStep / OnStepX only | Windows (.NET 4.8), iOS, Android. Free. | Built-in chart: tap-to-goto, search, target panel, altitude curve, time travel (goto locked when not "now") | "Tonight" planner, catalogs (Messier/NGC/IC/Caldwell/H400/Collinder), smart polar alignment from OnStep's multi-star error, in-house ASCOM driver, pulse calculator for DIY mounts | No plate solving, camera, image overlay, macOS/Linux/web or documented offline mode |
| **Touch N Stars (TNS)** | Anything NINA/PINS drives | Web, Android, iOS (Vue 3 + Capacitor). GPL-3. | Celestia Atlas (MIT; replaced Stellarium Web), offline surveys, horizon/landscape, framing with FOV, rotation, mosaic, and slew-and-centre | A full NINA remote: sequences, autofocus, PHD2, flats, TPPA, meridian flip | Needs NINA (+ Advanced API plugin) or PINS running. Generic mount layer, so it knows nothing about Polaris/OnStepX internals (pointing model, PEC, motor limits). |
| **SkySafari 8 Pro** | SynScan, LX200, Alpaca and others | iOS, Android, macOS | Mature planetarium. Plate-solves imported and Alpaca-camera images on the phone (about ≤2° by default, wider with optional data) and places them on the chart. | Polished chart, huge catalogs, phone solving | Generic mount client: no pointing model, sync guiding, mount limits or camera control. Some users report solving failures. |
| **NINA / PINS** | ASCOM/Alpaca (+ INDI in PINS) | NINA on Windows. PINS is a Linux/Pi fork of NINA (MPL-2.0) with TNS as its UI. | Framing assistant (NINA), Celestia Atlas via TNS | Imaging automation: sequencing, autofocus, guiding, solving, flats | Treats the mount as a generic ASCOM device. Slow to set up in the field without a laptop. |

**Positioning (draft, refine as capabilities are proven):** Alpaca Pilot is the easiest way to get sharp, well-framed images from a Benro Polaris or OnStepX mount.

**Lead message for v3.0 (Polaris first):** the Polaris app Benro should have built. Camera control, plate solving and multi-point alignment from your phone, with no PC needed. OnStepX support is the second chapter.

Other apps send commands and trust the mount. Our Driver watches the sky. It plate-solves to build the pointing model automatically, measures drift and periodic error, and keeps correcting all night. It does this whether it controls the motors itself (Polaris) or supervises the mount's own firmware (OnStepX). Pilot then shows that measured truth on a beautiful sky map: where the camera really points, where the mount can reach, and what to do next.

- **Versus MLAstro Hub / TRITON:** they're remote controls for the firmware. We add a closed loop the firmware can't run alone: plate-solved alignment with no star naming, sync guiding without a guide camera, measured PEC, and limits and residuals drawn on the sky.
- **Versus Touch N Stars / NINA:** they automate the imaging session for any mount. We make *this* mount perform and feel effortless, and hand the session to them when needed.
- **Your camera, fully in hand:** live view at high frame rate, real exposure and lens control (ISO, shutter, aperture), and focus in seconds, from the same app that points the mount. It works through the camera on the Polaris or a camera tethered to the Pi for OnStepX rigs. NINA, Hub and TRITON can't do this (GOAL 2).
- **The whole night, orchestrated (later):** owning the mount and the camera opens the door to running the sequence and mosaic too. The aim is a best-of-the-best sequencer built for these mounts (GOAL 5).
- **Your sky, your gallery:** finished images return to the sky map, placed exactly where they belong. Pilot becomes a personal atlas of everything you've captured. It helps you curate targets (best version, still to shoot, worth another night) and makes it easy to show off your work.
- **What makes it work:** a smart box between the mount and every app, and UX designed for one cold, dark night at a time.
- Tagline candidate: "Point true. Track true. Effortlessly."

### Strategy: Polaris first (revised Dec 2026)
New astro apps are arriving quickly, and generic mount control (OnStepX included) is becoming crowded. The Polaris is where we hold an advantage nobody else can easily copy: its protocol, its camera path and its control loop. So the order is revised to build on that:
1. **Camera support through the Polaris** (GOAL 2): live view, settings, capture and download over the Polaris's own camera connection, with no USB tether. This is the stepping stone for everything after it.
2. **MPA and plate solving without a MiniPC** (GOAL 3): frames come through the Polaris and are solved in the phone's browser, so a Polaris plus a phone can do multi-point alignment, Slew & Center and syncs. **This is the key differentiator.**
3. **Sky map** (GOAL 4): solved frames, live view and captures placed on the real sky.
4. **Enough shooting modes and sequencing to replace the Benro app's own functions** (GOAL 5): astro tracking, capture runs, panoramas and timelapse from Pilot, so Polaris users no longer need the Benro app. This replaces the app, not the firmware: nothing is flashed.
5. **OnStepX / SAL-33** (GOAL 7) continues as a **background bench job**: the comms suite on the ESP32 bench rig and the SAL-33, so it's ready when the architecture is.

**What "without a MiniPC" means:** the Driver still has to run somewhere, and it can't run on a phone (FAQ A6). So the Driver runs on the Polaris itself (via the Mount Mischief Toolkit or a native equivalent, see GOAL 1 "Polaris-hosted Driver") or on a Pi Zero 2W, and the phone's browser does the solving. The Driver forwards frames; it doesn't solve them. Sync guiding (continuous solving with no phone connected) stays on the Pi/Mini-PC tiers.

### Strategy: UX as a key differentiator
The experience is the product. Technical depth (QUEST, PEC, solving) only counts if it feels effortless. Aim for an experience astrophotographers describe as unbelievably easy and delightful, and judge every feature by that.
- **Graphic design:**
  - A coherent visual system: type, spacing, colour, iconography, motion.
  - Dark-adapted night palette (true red mode), legible at arm's length with cold fingers.
  - The sky map as the visual centrepiece.
  - Polished enough to sit beside the best consumer apps, not typical astronomy software.
- **Interaction design:**
  - Direct manipulation on the sky: tap to select, drag to frame, pinch to zoom, fling with momentum.
  - Large touch targets and immediate feedback.
  - Smooth 60 fps animated transitions that explain what the mount is doing.
  - Undo instead of confirm dialogs where safe, with confirmation kept for anything that moves hardware unexpectedly.
- **Workflow design:**
  - Model the night end to end: setup → connect → align → choose target → frame → capture/hand off to NINA → monitor → pack up.
  - Each step has one obvious next action, sensible defaults and progressive disclosure.
  - The app automates the tedious parts: plate-solved alignment, sync guiding, PEC, limits.
  - Explain problems in plain language with a fix ("Wi-Fi dropped, retrying"; "target sets behind your tree line at 23:40").
- **Practice:**
  - Write a design system before the sky-map UI.
  - Prototype interactions before building them (GOAL 4 Phase 0 controller-feel test).
  - Field-test with real users at night, under stress (GOAL 6 UX principles).
  - Measure time-to-first-image and the number of taps per task.
  - Treat UX regressions as bugs.
- Competitor UX is the bar to clear: MLAstro Hub's polished map, TRITON's "most operations with a single tap", Touch N Stars' tablet workflow.

### Strategy: the Driver as a smart box
- The Driver stays the brain. It runs between the mount and every client, like an ASIAIR for the mount: on the Polaris itself for the lightest portable rig, or on a Pi Zero 2W or Mini-PC. For OnStepX owners the pitch is: plug a Pi into your SAL-33 and gain the QUEST model, sync guiding, PEC analysis, on-device solving and the Pilot sky map, while NINA/PINS/ASIAIR still see a standard Alpaca/LX200 mount.
- Pilot stays a browser PWA served by the Driver. It works on any OS with no install. Wrapping it with Capacitor for the app stores is optional, for discoverability.
- A driverless "direct LX200 from the phone" mode is **not** planned. The value is in the Driver.

### NINA / PINS / TNS: complement, don't replace
The boundary rule: **Pilot owns the mount and the sky. NINA/PINS own the imaging session.**

| Area | Owner | Notes |
|---|---|---|
| Mount control, goto/sync, limits, park/home, tracking, PEC, backlash, pointing model | **Driver + Pilot** | Mount-specific depth that NINA/TNS cannot offer |
| Sky map, target selection, framing, panorama planning, Tonight planning | **Pilot** | NINA/TNS keep their own generic framing; Pilot's version is mount-aware |
| Quick plate-solve + sync for pointing refinement (no laptop) | **Driver + Pilot** | One shared solver core on two hosts (GOAL 3): the Driver (sync guiding, no client needed) and the browser (portable rigs without a Pi). Pilot displays all results (GOAL 4). |
| Polaris onboard camera as an Alpaca camera | **Driver** | Exposed to NINA/PINS too (GOAL 2) |
| Sequencing, autofocus, filter wheels, flats, dithering, long autoguiding sessions | **NINA / PINS** (for now) | Pilot shows status at most for now. A later goal (GOAL 5) may take over sequencing and mosaics once the mount and camera are both ours. |
| Phone/tablet remote for NINA sessions | **TNS** | Make the Driver a first-class mount in TNS/PINS. Don't compete with it. |

- Pilot may grow "light imaging" for Polaris-only users (preview, single capture, hinted solve, simple timelapse/pano runs using the existing pano workflow). That is a quick-session tool, not a NINA replacement. Anything needing a sequence, autofocus or a guide camera hands off to NINA/PINS.
- Interop: make solves and syncs from NINA/PINS appear on the Pilot sky map (they already arrive at the Driver through the ASCOM sync path), and let a NINA/TNS target or framing be sent into Pilot.
- Test the Driver as an Alpaca mount under PINS + TNS on a Pi 4/5 (PINS already lists Alpaca and OnStep support).

### Differentiators (priority order)
0. **UX excellence across every feature below** (see "UX as a key differentiator").
1. **Tight camera integration through the Polaris:** live view, full exposure/lens control, capture and download, and fast live-view autofocus, with no tether (GOAL 2). The Benro app is the benchmark to beat.
2. **MPA without a MiniPC:** frames through the Polaris, solved in the phone's browser and fed into QUEST/MAC as alignment points (GOAL 3). On the Pi/Mini-PC tiers the Driver solves too, adding sync guiding with no phone connected.
3. **Parity sky map:** bright stars, Milky Way, constellations, DSOs from Pilot's catalog, current/target reticles, tap-to-goto, search, Tonight panel. This matches TRITON and gets close to Hub (GOAL 4, Phases 1–3).
4. **Closed loop on the map:** each solve and sync shows its residual on the map, and solved images are placed by their WCS.
5. **Benro app replacement:** astro tracking, capture runs, panoramas and timelapse from Pilot, so the Benro app is no longer needed (GOAL 5).
6. **Mount truth on the map:**
   - Axis and slew limits, meridian-flip zones and park/home (EQ). Zenith keyhole and field-rotation rate (alt-az Polaris).
   - A preview of the slew path before goto, with limit and cable-wrap checks.
   - A heatmap of QUEST/sync residuals showing where to add sync points.
   - Hub only draws the meridian and limits.
7. **True-roll camera frame and panorama planning on the sky:** the Polaris rotator plus the existing Galactic Panorama workflow.
8. **Real horizon mask:** a horizon panorama captured with the Polaris camera feeds the Tonight planner's "visible from your yard" and the map's horizon. A 360° camera (GOAL 8) is a quicker single-shot alternative, and can add live obstruction and cloud views.
9. **Personal atlas and gallery:** the night's raw frames *and* the user's final processed images (from PixInsight, Siril and so on) return to the sky map, placed and scaled by plate solve.
   - **Accumulate:** solved frames and finished images build up across sessions into a personal atlas. Replay renders the sky at capture time.
   - **Import:** drag in a finished image; Pilot solves it and links it to its target, sessions and raw data (exposure total, filters, dates, equipment).
   - **Curate:** captured / in progress / wish list per target, the best version picked out, and "worth another night" prompts (more integration, a better season, a mosaic panel missing). These feed the Tonight planner.
   - **Show off:** zoom from the whole sky into your own image, a gallery view, a shareable page or image card with the image framed on the real sky with its details, and a slideshow or flythrough of your year.
   - Storage stays on the Driver/Pi or the user's PC. Sharing is opt-in.
10. **AR pointing on phones:** point the phone, tap, goto (`DeviceOrientationEvent` driving the same view controller).
11. **Offline-first PWA:** a service worker caches the app and star tiles, so it works with no internet in the field.
12. **OnStepX depth:** QUEST model, sync guiding, PEC analysis and the Pilot sky map for SAL-33 owners (GOAL 7).

### Capabilities contract
Pilot renders its controls and map overlays from a capabilities record published by each piece of equipment, instead of branching on Polaris vs OnStepX. One client can then be best-in-class across mount families. **Defined once in GOAL 1 ("Capabilities contract").** GOAL 7 adds the OnStepX correction channels.

### Suggested order (first steps, revised Dec 2026 for Polaris first)
1. **Close planning** (done Dec 2026), then this revision.
2. **Polaris groundwork, with no behaviour change** (GOAL 1 Phase 0):
   - split the comms functions out of `polaris.py` (the camera protocol needs this anyway)
   - an injected clock
   - map every `Polaris` call
   - inventory the `Polaris:` actions
   - rationalise the test suite (see Test strategy)
   - keep tests and ConformU passing at each step
3. **Camera protocol spike, a go/no-go gate** (GOAL 2 Phase 0): capture the Benro app's camera traffic and confirm we can take a frame, download it or a preview over Wi-Fi, get live view and get/set settings. Measure frame transfer time. If frames can't come through the Polaris fast enough, rethink before going further (R4, R14).
4. **Polaris-hosted Driver decision** (GOAL 1 "Polaris-hosted Driver"): evaluate the Mount Mischief Toolkit and decide whether to keep using it or do the equivalent natively in the Driver.
5. **Camera API with the Polaris backend** (GOAL 2 Phases 1–2), built as a GOAL 1 equipment module so it isn't redone later, plus the Pilot camera screens: Benro app parity, then better.
6. **Browser solving and MPA without a MiniPC** (GOAL 3, browser host first), then the Driver host for sync guiding.
7. **Sky map** (GOAL 4 Phases 0–4): parity map, then live view, solved frames and captures on the sky. Sky map Phase 0 and the design system (GOAL 6) can start alongside steps 3–6.
8. **Shooting modes and sequencing** (GOAL 5): replace the Benro app's astro functions, then grow into sequences and mosaics.
9. **Differentiators:** AR, horizon mask, pointing heatmap, gallery and curation.
10. **OnStepX and the rest:** GOAL 1 Phases 1–5 and GOAL 7's SAL-33 equipment (the bench job feeds in here), then the 360° camera (GOAL 8), client apps (GOAL 9), PHD2 on the Pi (GOAL 10) and INDI (GOAL 11).

**Background bench job (any time):** the OnStepX comms suite as the real module plus its thin CLI client (GOAL 7 Phase 0), proven on the ESP32 bench rig, then the SAL-33 (connect, read, goto, sync, park), measuring latency and rate offsets.

### Release approach
- **v3.0 via a new Kickstarter** (see GOAL 1 "Project Rename and Launch"). The distribution model stays backer-based, so the "next developer" in GOAL 1 means the project team, contributors and backers who build equipment modules. Revisit if the licence model changes.
- **Scope is adaptive:** what ships in v3.0 depends on progress through the goals. The minimum credible v3.0 is Polaris camera control plus MPA without a MiniPC (GOALs 2 and 3, on the GOAL 1 groundwork). The sky map, Benro app replacement and SAL-33 support join as they mature. Decide at each milestone rather than up front.
- **Testing and feedback:** jdm is the initial tester across all equipment. Discord testers are brought in per goal as each reaches beta.
- **Partnerships:** review later. A Benro partnership has been sought many times without success, so plan to work without one. An MLAstro relationship is still to be explored.

### Hosting targets
| Host | Driver | Control loop | Solving | Notes |
|---|---|---|---|---|
| **On the Polaris** (Mount Mischief Toolkit today, or native; see GOAL 1) | Yes | Polaris controller | Browser (phone) | Weakest CPU; the headline portable rig: Polaris + phone, no extra box. Driver forwards frames, doesn't solve |
| **Pi Zero 2W** | Yes | Polaris controller / OnStepX supervisor | Driver (hinted) or browser | The default smart box; ~416 MB usable RAM; single USB port shared with Wi-Fi |
| **Pi 4/5** | Yes | Both | Driver (hinted + blind) | Needed for USB-tethered cameras and live view at high frame rates |
| **Mini-PC (x86)** | Yes | Both | Driver (full) | Alongside NINA |
| **Phone/tablet** | No (Pilot only) | – | Browser (portable MPA) | All rendering; portable solving |

- **Build targets:** Python on arm64 and x86; Rust solver wheels for arm64 and x86, plus WASM.
- **Feature availability per host** is reported through capabilities, so Pilot hides what a host can't do.

### Safety
- **Expose the mount's own safety parameters in Pilot,** rather than invent new ones: OnStepX horizon/overhead limits, meridian limits, axis limits, park/home and auto-flip (GOAL 7), and the Polaris motor angle limits. Show them as overlays on the sky map (differentiator "Mount truth on the map").
- **Driver writes to firmware are deliberate:** model coefficients, PEC table, limits and backlash. Each write is:
  - validated against firmware bounds
  - read back to confirm
  - logged
  - reversible (save the previous value)
- Never loosen a safety limit silently. Changes to limits need an explicit user action in Pilot.
- Respect the firmware's limits in all Driver-originated moves (gotos, pano, orbitals, sequencer), and show the slew path before goto (differentiator "Mount truth on the map").
- Heed vendor warnings, e.g. the SAL-33 unbraked-motor risk after firmware flashing, in docs and Pilot prompts.

### Test strategy
- **Rationalise the test suite** as part of GOAL 1 Phase 0. Today there are driver unit tests, ConformU runs and analysis notebooks, and Pilot has **no tests**.
- **Layers:**
  1. Pure unit tests for `core/`, deterministic with the injected clock.
  2. Comms tests against fake transports and recorded sessions.
  3. Shared equipment contract tests (GOAL 1), run against the simulator and each equipment module.
  4. ConformU per Alpaca device.
  5. Pilot: vitest for stores and `sky/core`, plus a few end-to-end flows against the simulator.
  6. **Hardware-in-the-loop sessions** on real equipment (Polaris, SAL-33, ESP32 bench rig, cameras), scripted and logged so results are comparable between releases.
- **CI runs layers 1–5;** layer 6 runs before each release and each goal milestone.
- **The release checklist** references the rationalised suite.

### Risk register
| # | Risk | Impact | Likelihood | Mitigation | Goal |
|---|---|---|---|---|---|
| R1 | Polaris refactor breaks tracking/PID behaviour for existing users | High | Medium | No-behaviour-change Phase 1; contract tests, ConformU and HIL sessions green at every step; injected clock first | 1 |
| R2 | OnStepX rate offsets don't apply smoothly, weakening sync guiding/PEC drift | High | Medium | GOAL 7 Phase 0 on bench and SAL-33; fall back to pulses | 7 |
| R3 | Wi-Fi latency too high for guiding on OnStepX | Medium | Medium | USB for guiding; measure in Phase 0 | 7 |
| R4 | Polaris camera/live-view protocol can't be fully reverse-engineered. **Now on the critical path** | High | Medium | Benro app benchmark + Ghidra work early; gphoto2 tethered backend as alternative | 2 |
| R5 | Pi Zero 2W too weak for control loop + solving + live view together | High | Medium | Separate process for heavy work; browser solving; recommend Pi 4/5 for cameras | 1, 2, 3 |
| R6 | Sky map not smooth on older phones/tablets | Medium | Medium | GOAL 4 Phase 0 device check; WebGL2 fallback; magnitude limits by device | 4 |
| R7 | Rust toolchain/WASM adds build complexity | Medium | Medium | Python prototype first; CI for both targets; bundle-size check | 3 |
| R8 | Driver writes to OnStepX firmware cause unsafe motion or a bad model | High | Low | Validate, read back, log, reversible; never loosen limits silently (Safety) | 7 |
| R9 | Scope too large for the team | Medium | High | Iterative goals with Phase 0 gates; adaptive v3.0 scope; defer later goals | All |
| R10 | Competitors (Hub, SkySafari, TNS) close the gap | Medium | Medium | Focus on mount truth, camera integration and UX; review the landscape at each milestone | 0 |
| R11 | Licence restrictions limit community growth and third-party equipment modules | Medium | Medium | Revisit at v3 Kickstarter; keep interfaces clean so the model can change | 0, 1 |
| R12 | Gaia/constellation/texture data licences unsuitable | Low | Low | GOAL 4 Phase 0 licence check | 4 |
| R13 | Vendor SDK/gphoto2 licence incompatible with distribution | Medium | Low | Licence check in GOAL 2 Phase 0; use command-line tools if needed | 2 |
| R14 | Frames through the Polaris over Wi-Fi are too slow or too small for solving (full-size download time, preview resolution) | High | Medium | Measure in the GOAL 2 spike; solve from previews or JPEG thumbnails with hints; star detection on the Driver sending centroids only | 2, 3 |
| R15 | Running the Driver on the Polaris depends on a third-party tool, or breaks with Benro firmware updates or SD card limits | Medium | Medium | GOAL 1 "Polaris-hosted Driver" evaluation; native installer if needed; Pi Zero 2W as the fallback host | 1 |
| R16 | Replacing Benro app functions misses modes users rely on | Medium | Medium | Inventory the Benro app modes in GOAL 5 Phase 0; keep the Benro app usable alongside Pilot | 5 |

Review the register at each goal milestone. R4 and R14 are the top risks for the Polaris-first order; the GOAL 2 spike tackles both first.

## GOAL 1 - Equipment-Based, Multi-Device Architecture (Polaris first, SAL-33 next)

**Goal:** Refactor the Alpaca Driver and Alpaca Pilot so the Benro Polaris becomes one supported piece of equipment among several, with the MLAstro SAL-33 as the second. The user chooses the equipment they own, and the Alpaca devices, features and Pilot pages they get follow from that equipment. Under the Polaris-first order (GOAL 0), Phase 0 is groundwork for the Polaris camera (GOAL 2), and the camera is built as an equipment module from the start; Phases 1–5 follow for OnStepX. This is the structural work that GOAL 7 (OnStepX support) depends on, and it leaves room for other Alpaca device types (rotators, cameras, switches, focusers) without over-engineering for them now. Placeholder docs for the SAL-33 are in `project/sal-33/` (user manual, forum notes, pin map).

**Benefits:** One driver and one Pilot for several pieces of equipment, so SAL-33 support doesn't mean a fork. Users never configure device types or device numbers: they add "Benro Polaris" or "MLAstro SAL-33" and get the right devices and pages. Similar mounts (WD-20E, FG-17, AM5N) become thin equipment entries over shared OnStepX code. Sets up GOALs 2 (Camera), 8 (360° camera) and 11 (INDI) to sit on generic device interfaces rather than Polaris internals.

### Principles
- **User perspective first:** the user's choice of equipment drives everything. The Driver derives which Alpaca devices to expose, with what capabilities and actions; the Pilot shows only the pages and controls that equipment supports.
- **Clear layers with one dependency rule:** seven layers, from interfaces at the edge to a pure domain core at the centre, plus cross-cutting platform services (see Layers below). Keep each layer as small as it can be, and don't build framework machinery until a second piece of equipment actually needs it.
- **Comms separated in every piece of equipment:** each equipment module has a `comms` sub-package that owns talking to the hardware:
  - transport (TCP, serial, BLE)
  - connect/reconnect
  - message framing and parsing
  - request/response correlation
  - unsolicited telemetry
  - typed async command methods

  It knows nothing about Alpaca, control loops or Pilot, and the rest of the equipment calls it only through those typed methods. This is a module boundary inside the equipment, not a shared framework.
- **Designed for the next developer:** every architecture decision is judged by what a developer must write to add a new piece of equipment (see "Adding new equipment" below).
- **Composition, not subclassing:** the generic Alpaca `Telescope` holds an equipment-supplied implementation of a small interface. There is no `PolarisTelescope(Telescope)` subclass.
- **No behaviour change for Polaris users** until the SAL-33 lands; existing configs, NINA sequences and scripts keep working.

### Current coupling (what has to move)
- `telescope.py`, `rotator.py`, `discovery_alpaca.py` and `main.py` import and hold the `Polaris` object directly; Alpaca endpoint logic calls Polaris methods (`polaris.findHome()`, `polaris.connectionquery()`, etc.).
- Device metadata is Polaris-specific (`Name = 'Alpaca Benro Polaris Telescope'`), and custom Device Actions are all namespaced `Polaris:` (about 78 in `telescope.py`); Pilot calls these by name in `useActionRegistry.ts`, `stores/device.ts`, `stores/status.ts`, `ConnectPage.vue`, `DashboardPage.vue` and the Analyse pages.
- `config.toml` mixes driver-wide settings with Polaris ones (`polaris_ip_address`, `polaris_port`, `polaris_wifi_password`, BLE, motor/PID/Kalman tuning).
- `control*.py`, `speed_controller.py`, `kinematics_mac.py`, `ble_service.py`, `join_wifi.py` and `tracking_restore.py` exist because the Polaris has no closed-loop goto/tracking of its own. An OnStepX mount does its own kinematics, tracking, PEC and meridian flips, so most of this stack does not apply to it.

### Layers
From the outside in:

| Layer | Contains | Rule |
|---|---|---|
| **1. Interfaces (inbound)** | Alpaca HTTP and discovery, the Pilot REST/WebSocket API, static web, the Stellarium/SynScan server (today's `stellarium.py`: Stellarium binary protocol + Sky-Watcher SynScan hand-controller protocol), later an LX200 server (GOAL 9) and INDI/MCP | Thin: translates requests into device and service calls. No logic, no state. Alpaca is one way in among several, not the root of the Driver. |
| **2. Devices** | Generic Alpaca device behaviour (telescope, rotator, later camera/focuser/switch): client-set values, Alpaca rules, action routing (`Pilot:` / equipment actions) | Knows the device interfaces, not equipment internals |
| **3. Services** | Pointing (the shared pointing layer: frames and alignment corrections for the dashboard), alignment/model fitting, sync guiding, PEC drift, solving (GOAL 3), camera session and focus (GOAL 2), pano/mosaic, planner, gallery, later sequencer (GOAL 5) | Orchestrates. Uses equipment only through device interfaces and correction channels (GOAL 7). |
| **4. Domain core** | Frames, time, quaternions, orbitals, shared kinematics, model fitting, PEC estimators, solver algorithms | **Pure: no I/O, no asyncio, no clock reads.** Deterministic and unit-testable. |
| **5. State and events** | One observable store for equipment, device and session state (incl. site), an event bus, and the telemetry stream Pilot subscribes to | One owner per piece of state; everything else reads or subscribes. Removes duplicated flags such as `_tracking` vs `_tracking_in_benro`. |
| **6. Equipment** | `equipment.py` declarations, device implementations (Polaris controller / OnStepX supervisor), capabilities | Reports raw state into the store and acts on commands |
| **7. Comms** | Transport, framing, protocol and telemetry parsing per equipment (`equipment/<x>/comms/`) | Knows nothing above it |

**Protocol directions:** the Driver *serves* Stellarium/SynScan (and later LX200) to apps through `interfaces/`, but is a *client* of OnStepX's extended LX200 through `equipment/onstepx/comms/`. These are different protocols in opposite directions and are kept apart.

**Dependency rule:** the domain core sits at the centre and depends on nothing. Each other layer depends only on layers nearer the core. Interfaces (1) and comms (7) are both adapters at the edge. No layer reaches outward.

**Cross-cutting platform services (`platform/`):**
- **Runtime and scheduling:** asyncio task ownership and priorities. Protect the Polaris 5 Hz control loop from being starved on a Pi Zero 2W: run heavy work (solving, image decoding, live-view processing) in a **separate process**, and keep the control loop on its own task with timing monitoring and late-tick warnings.
- **Injected clock:** nothing reads `datetime.now()` / `time.time()` directly. This enables Replay at capture time, deterministic tests, the simulator and "time travel" planning.
- **Config and settings:** schema, defaults, migration and per-equipment sections. Pilot generates its setup forms from the schema.
- **Persistence:** one storage service with defined formats for alignment models, PEC profiles, images and WCS, gallery and curation, sequences and logs, rather than files written from all over the code.
- **Diagnostics:** logging and the telemetry recording that feeds the Analyse pages and notebooks.
- **Security:** today the Driver trusts the local network with no authentication. Once it moves hardware and runs sessions unattended, consider a pairing token for control commands, separate from read-only access.
- **Simulation and test harness:** fake transports, the simulator equipment, recorded sessions and the injected clock, so every layer can be tested without hardware.

**Pilot mirrors the layers:**
- API client
- stores (state)
- pure `sky/core`
- feature modules
- UI components

Messages between Driver and Pilot (status/telemetry, capabilities, WCS, frames) get a shared JSON schema so the two sides stay in step.

### Proposed structure
```
driver/
  interfaces/      Inbound adapters (layer 1):
    alpaca/        Alpaca HTTP + discovery (app_api, discovery_alpaca, discovery_mdns)
    pilot/         Pilot REST + WebSocket (app_socket, management)
    web/           Static Pilot files (app_web)
    synscan_server/ Stellarium binary + SynScan protocols for Stellarium/Stellarium Plus (stellarium.py)
    lx200_server/  Future (GOAL 9): plain Meade LX200 served to ASIAIR/PINS etc. May share command
                   parsing with equipment/onstepx/comms, but is a separate server-side module.
  devices/         Generic Alpaca devices + the small interfaces equipment implements (layer 2):
                   telescope.py (ITelescopeV3), rotator.py; later camera.py, switch.py, focuser.py
  services/        Layer 3: pointing, alignment, guiding, pec, solve, camera, focus, pano,
                   planner, gallery; later sequencer
  core/            Layer 4 (pure): quaternion, frames, time, shared kinematics, orbitals maths,
                   model fitting, estimators, solver algorithms
  state/           Layer 5: store, events, telemetry stream, site
  equipment/       Layers 6-7:
    polaris/       equipment.py (what it provides); comms/ (Polaris protocol: transport, framing,
                   parsing, 517/518 telemetry, response queues, reconnect, ble_service, join_wifi);
                   core (session state); telescope and rotator implementations, control*, speed_controller,
                   kinematics_mac, tracking_restore, Polaris-only actions and settings
    onstepx/       Shared OnStepX code: comms/ (extended LX200 command suite over TCP, USB serial
                   and Bluetooth, written as the real Driver module from Phase 0), the telescope
                   implementation as a supervisor adapter (see GOAL 7); later focuser/rotator/switch
    sal33/         equipment.py: SAL-33 over onstepx, with its defaults (ports, rates, limits,
                   load chart) and SAL-33-specific Pilot pages
    simulator/     In-process equipment for tests, ConformU and Pilot development
  platform/        Cross-cutting: runtime/tasks, clock, config, persistence, log, exceptions,
                   security; gps_receiver
  data/            Catalog, presets (read through services, not imported by core)
```

### Capabilities contract
The single definition, used by Pilot (controls, pages, sky-map overlays), by services (choice of correction channel) and by Alpaca (`Can*` flags, `SupportedActions`). Each piece of equipment publishes:
- **geometry:** EQ / alt-az / three-axis head
- **devices provided:** telescope, rotator, camera, etc.
- **limits:** axis, horizon, overhead, meridian; park/home; meridian flip; pier side
- **motion:** tracking rates, slew rates, pulse guiding, who closes the loop (controller vs supervisor)
- **alignment model:** QUEST/MAC, or the firmware's native model
- **PEC type**
- **correction channels:** model write, sync, rate offsets, pulses, PEC table, backlash
- **safety parameters:** exposed read-only or editable, see GOAL 0 Safety
- **supported `Pilot:` and equipment-specific actions**

The record is versioned (see "Adding new equipment").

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
- **Who controls the motion (outer vs inner loop):** the Driver owns *where to point and how fast* (coordinate frames, orbitals, model corrections, pano, trajectory); the equipment's firmware owns *making the motors do it* where it can (stepping, limits, meridian flips, cable-snag, park/home, pointing memory, pulse-guide timing). For the Polaris the Driver must do both, so the Kalman/PID/speed-controller inner loop stays in `equipment/polaris`. For OnStepX the Driver is a **supervisor** (GOAL 7):
    - OnStepX does goto, tracking and guiding. The Driver reads positions back and computes all three frames for the dashboard, so the UI matches the Polaris.
    - It pushes corrections through the firmware's correction channels (model, sync, rate offsets, pulses, PEC table).
    - A faster rate-offset refresh (about 1 Hz) for orbitals and satellites is the only near-real-time case, and is deferred.
    Consistent dashboards need consistent telemetry, not the same control loop. Split today's control code accordingly: frames, orbitals, trajectory planning and alignment corrections move to `core/` (pure maths) and `services/` (pointing, alignment); Polaris motor estimation and control stay equipment-specific. Use either OnStepX's pointing model or the Driver's alignment correction, not both.
- **Actions:** rename all Device Actions to `Pilot:xxxx` (e.g. `Pilot:MoveAxis`, `Pilot:SlewRelative`, `Pilot:Pano`, `Pilot:RestartDriver`), unless an action really is equipment-specific. Those keep an equipment prefix: `Polaris:` (e.g. BLE pairing, worm-profile test, Polaris firmware mode) or `OnStepX:` (e.g. firmware model/PEC table, driver currents).
  - Default to `Pilot:`. An equipment prefix needs a reason: it only makes sense for that hardware.
  - Equipment declares which `Pilot:` actions it supports (in `SupportedActions` and the capabilities record), so a generic action can be absent on equipment that can't do it.
  - Keep `Polaris:` aliases for the renamed actions for one release, so existing NINA scripts and older Pilot builds keep working.
- **Config migration:** move `polaris_*` keys into a Polaris `[[equipment]]` entry, migrating existing `config.toml` files automatically on first run.
- **Rotator:** the Polaris rotator is the astro-head roll axis; a SAL-33 has none, so a Rotator device is registered only when the equipment provides one.

### Adding new equipment (developer experience)
The test of this architecture is how little a developer must write to support a new piece of equipment, and how clearly they're told what that is. Target: a developer adding a new LX200-family mount, or a simple focuser, writes only the items below, with no edits to `interfaces/`, `devices/`, `services/`, `core/`, `state/`, `platform/` or Pilot core.

**What a developer writes:**
1. **`equipment.py`, a declaration:**
   - name and manufacturer
   - the Alpaca devices provided
   - the capabilities record, including correction channels (GOAL 7)
   - Device Actions
   - a connection-settings schema (Pilot renders the setup form from it)
   - the Pilot features to show
2. **`comms/`:** the protocol module (transport, framing, typed async commands, telemetry), following the shape of the Polaris and OnStepX comms modules.
3. **Device implementations:** the small per-device-type interfaces (telescope, rotator, later camera/focuser/switch), mapping interface calls onto comms commands and reporting raw position/state for the shared pointing layer.
4. **Optional:** a Pilot feature module (`features/<equipment>/`) for equipment-specific pages or widgets, and only if the generic pages built from capabilities aren't enough.

**What the project provides:**
- **Reference implementations at three sizes:**
  - `simulator/`: minimal
  - `onstepx/` + `sal33/`: a supervisor over capable firmware
  - `polaris/`: a full controller
- **Shared contract tests** (pytest, parameterised by equipment) that every equipment must pass, using a fake transport, plus ConformU per Alpaca device.
- **A template/scaffold** for a new equipment module, and a "How to add equipment" developer doc with a worked example (e.g. a thin LX200-variant mount over `onstepx`).
- **Small, stable, versioned interfaces:** changes to the device interfaces or capability record are deliberate and noted in release notes, so out-of-tree equipment modules don't break silently.

**Phase 0 check:** after the OnStepX comms suite and the Polaris comms split, list what had to be written for each, and simplify the interfaces until the list above is true.

### Polaris-hosted Driver: Mount Mischief Toolkit or native?
Running the Driver on the Polaris itself is what makes "Polaris + phone, no MiniPC" possible. Today the community Mount Mischief Toolkit (jmtanous, Android app, experimental) installs the Driver and Pilot onto the Polaris SD card and starts and monitors it, without modifying the firmware. Explore it, then decide whether to keep using it or do the equivalent natively in the Driver.
- **Explore:** how it installs, starts, updates and supervises the Driver; what it changes on the SD card; its licence and maintenance; Android-only vs iOS users; behaviour across Benro firmware updates.
- **Measure on the Polaris:** CPU, memory and storage headroom with the Driver running, and whether the 5 Hz control loop keeps its timing while forwarding camera frames.
- **Options:**
  1. **Keep using the Toolkit:** least work; depends on a third party and on Android.
  2. **Work with its author:** contribute, or agree a supported install path.
  3. **Native:** the Driver ships its own Polaris install/update path (e.g. from Pilot or a desktop/web installer), runs a slimmed profile on the Polaris, and reports the host through capabilities.
- **Decide** after the GOAL 2 camera spike, since the Polaris load with camera traffic affects the answer. Record the decision here and in the hosting table.

### Phase 0 — Risk Reduction Prototypes
- OnStepX comms suite and SAL-33 protocol tests: see GOAL 7 Phase 0 (all OnStepX work lives in GOAL 7).
- Assume following Polaris Advanced Control functionality always enabled (Kalman, Rotator, Slewing, Goto, PID, Orbitals, SCC=SGA, Speed Control). ie dont bother supporting old Polaris firmware controlled slewing, goto and control.
- Map every `Polaris` call made from `telescope.py`, `rotator.py`, `discovery_alpaca.py` and the socket/status stream, to derive the telescope and rotator interfaces from real usage.
- Divide polaris.py file into more modular files, grouped by type of function. eg separate alpaca vs polaris comms vs core. **Separate the comms functions first:** move the Polaris protocol into `equipment/polaris/comms/` (connection, framing, message parsing, response queues, 517/518 telemetry, reconnect, BLE/Wi-Fi join) with typed methods, so its shape matches the OnStepX comms suite. The two then become the template for any future equipment's comms.
- Inventory every `Polaris:` action and every Pilot page/store that uses one, and tag each as generic (becomes `Pilot:`), Polaris-only (stays `Polaris:`) or OnStepX-equivalent (needs an `OnStepX:` or shared `Pilot:` counterpart).
- **Runtime/process split:** measure the Polaris control-loop timing on a Pi Zero 2W under load (HTTP, WebSocket stream, a solve, image decode), and prototype running heavy work in a separate process so the 5 Hz loop never misses ticks.
- **Injected clock:** introduce a clock service and route current time reads through it, starting with `polaris.py`/`control*.py`, before files move.
- Run ConformU against the simulator early, to keep the Alpaca layer honest while it is being moved.

### Phase 1 — Extract the Polaris Equipment (no behaviour change)
Create the layer folders (`interfaces/`, `devices/`, `services/`, `core/`, `state/`, `platform/`, `equipment/polaris/`), move files, and put the Polaris behind the telescope and rotator interfaces. The generic devices talk only to the interfaces. All existing unit tests, ConformU and Pilot flows must pass unchanged. Add the simulator equipment module.

#### State split for `polaris.py`
Two kinds of state live in different places: what the client asked for (targets, rates, guide rates, connected clients) belongs to the Alpaca device; what the hardware is actually doing (position, slewing, tracking, parked) belongs to the equipment, and devices read it through the interface. Devices never keep their own copy of hardware truth (today's duplicated flags, e.g. `_tracking` vs `_tracking_in_benro`, are where sync bugs come from).

| Home | State from `Polaris.__init__` |
| --- | --- |
| **Driver-wide site and clock** (`state/` for site, `platform/` clock; one per Driver, shared by all equipment) | `_sitelatitude`, `_sitelongitude`, `_siteelevation`, `_sitepressure`, `_observer`, `_siderealtime` |
| **`devices/telescope.py`** (client-set values and Alpaca bookkeeping) | `_targetrightascension`, `_targetdeclination`, `_trackingrate`, `_rightascensionrate`, `_declinationrate`, `_guideraterightascension`, `_guideratedeclination`, `_slewsettletime`, `_focallength`, `_focalratio`, `_aperturediameter`, `_aperturearea`, `_equatorialsystem`, `_alignmentmode`, `_doesrefraction`, `_connections`, `_supportedactions` (generic plus the equipment's) |
| **`devices/rotator.py`** | `_targetpositionangle`, `_rotator_reverse`, and its share of `_connections` |
| **Derived, not stored** | All `_can*` flags, `_axisrates`, `_trackingrates`, `_axis_ASCOM_slewing_rates`: answered from the equipment's capabilities |
| **Shared pointing layer** (`services/pointing` using `core/`; computed once per piece of equipment, read by telescope, rotator and the Pilot dashboard) | `_rightascension`, `_declination`, `_altitude`, `_azimuth`, `_roll`, `_rotation`, `_parallactic_angle`, `_position_angle`, the `_p_*` predicted values, `_history`, and the alignment corrections `_aim_*`, `_adj_*`, `_adj_sync_*`, `_N_point_alignment_results` |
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
Equipment picker in Setup, per-equipment Connect flow (Polaris BLE/hotspot vs SAL-33 WiFi/USB), generic `Pilot:` actions (with `Polaris:` aliases for one release) plus `OnStepX:` actions where needed, and SAL-33 pages (firmware version, driver currents, home/park, slew limits, load chart).

### Phase 5 — Several Pieces of Equipment at Once
Run more than one piece of equipment concurrently (two mounts, or a mount plus a camera or switch), each with its own devices, lifecycle and status. This is the base for GOAL 2 (Camera), GOAL 8 (360° camera), GOAL 11 (INDI) and future switch/focuser support.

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
- [ ] **Names inside the software:** rename over a release with backwards-compatible aliases, not on rename day: Pi service `polaris-driver.service`, Windows install folder, Docker image names, `ap.local` mDNS name. (Actions move to `Pilot:` under this goal; see Design decisions.) Alpaca device names shown in NINA become per equipment under this goal anyway.

### Open Questions
- Final project name (see Project Rename and Launch): "Alpaca Pilot" or another?
- One piece of equipment at a time in v3.0 with concurrent equipment in v3.x, or concurrent from the start?
- Which existing driver-side features apply to OnStepX is answered by GOAL 7's feature mapping table. Its Phase 0 risks (rate offsets, model limits, latency, PEC phase) confirm it on hardware.


## GOAL 2 - Camera Control: Live View, Exposure, Lens and Focus

**Goal:** Tight camera integration as a headline differentiator. The Driver provides one high-level **Camera API**, with backends for the camera on the Polaris (Benro protocol) and for a camera tethered to the Pi/Mini-PC (gphoto2, for OnStepX rigs). Pilot uses it the same way for every backend:
- high-frame-rate live view
- full exposure and lens control (ISO, shutter/bulb, aperture, white balance, format, drive mode)
- lens focus drive
- capture and download

The same API also backs a standard Alpaca `ICameraV3` device, so NINA/CCDciel/PINS can still run sequences.

**Why:** NINA's autofocus and DSLR handling are slow and cumbersome. Every step is a full exposure plus a download, and the curve fit takes minutes. SharpCap and EOS Utility feel far better because they stream live view at high frame rate, so focusing and framing are interactive. Neither MLAstro Hub nor TRITON controls a camera at all. Pilot can combine live view with the mount and the sky map in one app.

**Priority (Polaris first):** the Polaris backend comes first and Phase 0 is a go/no-go gate on getting frames through the Polaris (GOAL 0 risks R4, R14). The gphoto2 backend follows for OnStepX rigs.

**Reference model:** the Benro Polaris app already streams live view well and exposes more camera capability than other simple camera interfaces. Use it as:
1. the **benchmark** for latency, frame rate, settings coverage and ease of use, compared side by side;
2. a **source**: reuse its protocol (via the `ghidra_polestar_app` / `Polaris_Internal_*` reverse engineering) for the Polaris backend.

Pilot must match it, then exceed it with the sky map, focus metrics and autofocus.

**Benefits:**
- Focus in seconds rather than minutes.
- Frame interactively on live view.
- Full exposure and lens control from the app that points the mount.
- No USB tether needed with the Polaris backend.
- One Alpaca camera that NINA/CCDciel/PINS can use as well.

### Camera API (Driver)
- **Capabilities:** the settings available and their allowed values, depending on body and lens. Pilot builds its controls from this.
- **Settings get/set:** ISO, shutter (incl. bulb), aperture, white balance, EV, image format (RAW/JPEG), drive mode, mirror lock-up, long-exposure noise reduction, etc.
- **Live view:** JPEG frames passed straight through to Pilot over the existing WebSocket (no decode on the Pi), with variable resolution/frame rate and the body's magnified live view (5×/10×) for focus.
- **Focus drive:** step the lens near/far by small, medium or large steps where supported (e.g. Canon manual focus drive via gphoto2).
- **Capture/download:** single shots, sequences and bulb. Results go to the solver (GOAL 3) and to the gallery (GOAL 0, differentiator "Personal atlas and gallery").
- **Alpaca `ICameraV3`:** a facade over the same API (Connected, CameraState, StartExposure, ImageReady, ImageArray, Gain/ISO, exposure). Run ConformU against it. This also lets SkySafari 8 Pro pull frames from the Polaris camera through Alpaca, solve them on the phone and sync back. That is cheap interop for portable users.

### Camera command model: mirror the Polaris protocol
The Polaris already has a remote protocol for a camera it drives through gphoto. The Driver's camera command set mirrors the **request/response commands the Polaris uses**, so the Driver talks to a locally tethered camera (gphoto2 on the Pi/Mini-PC) the same way it talks to a camera proxied through the Polaris.
- **One command vocabulary:** setting names, value lists, capture, live view, file listing and download follow the Polaris commands and replies. Because the Polaris itself sits on gphoto, its settings should map closely onto gphoto2 config keys.
- **Polaris backend** = a near 1:1 pass-through of those commands over the Benro protocol (inside `equipment/polaris/comms/`).
- **Local gphoto2 backend** = a small local "Polaris-style" camera service implementing the same commands on top of libgphoto2.
- **Above both,** the typed Camera API stays the same for Pilot, services and the Alpaca `ICameraV3` facade. Both backends pass one shared camera contract test suite (GOAL 1 contract tests).
- Mirror the *semantics and naming*, not wire-level quirks. Where the Polaris protocol is limited or awkward, extend the shared command set cleanly; the Polaris backend then reports the extension as unsupported in its capabilities.

### Backends
1. **Polaris / Benro protocol:** the camera on the Polaris. Builds on the protocol seen in `polaris.py`:
   - the `_polaris_mode` switch (Photo/Pano/Focus/Timelapse/HDR/Astro/Video)
   - FILE (`771`) / STORAGE (`775`)
   - the live view and camera-settings messages the Benro app uses, still to be identified
2. **Local gphoto2:** a camera USB-tethered to the Pi/Mini-PC (OnStepX rigs, or a Polaris user who prefers a tether).
   - Coverage is strongest for Canon, good for Nikon, patchier for Sony/Fuji.
   - libgphoto2 is LGPL; confirm that dynamic linking, or calling the `gphoto2` command-line tool, is compatible with our distribution licence.
3. **Later / out of scope for now:** dedicated astro cameras through vendor SDKs.

### Pilot features
- **Live view panel,** and live view placed on the sky map at its true position and roll (GOAL 4). A solve every few seconds while framing.
- **Focus assistant:**
  - HFR/FWHM, star count and a contrast score computed in the browser from live view frames
  - a Bahtinov mask helper
  - magnified live view
  - near/far focus buttons
- **Fast autofocus:** the Driver owns the loop (step, measure, fit) using live view metrics, so it survives the phone sleeping. Target seconds, not minutes. The focus curve is drawn live.
- **Exposure helpers:**
  - histogram and star-saturation warnings
  - the longest untrailed exposure for the current focal length
  - ISO guidance
- **Settings per target and session,** remembered and restored.

### Phase 0 — Risk Reduction Prototypes
- **Benro app benchmark:** measure the app's live view latency, frame rate and resolution, and list the camera settings it exposes, per body tested.
- **Camera command map:** document every Polaris camera request/response (settings get/set, value lists, capture, live view, file list/download), and map each one to its gphoto2 config key or action. This becomes the shared camera command set for both backends.
- **Polaris protocol:** identify the live view and camera-settings messages the Benro app uses (packet capture, plus the Ghidra work). Confirm we can get frames, get/set exposure settings, trigger capture and download files. The whole Polaris backend depends on this.
- **gphoto2 on a Pi Zero 2W:** live view frame rate and CPU load on Canon, Nikon and Sony bodies, with the single USB port shared with the Wi-Fi adapter. Also compare against a Pi 4/5 and a Mini-PC.
- **Focus drive:** which bodies and lenses accept step-by-step focus commands, and how repeatable the steps are.
- **Alpaca timing:** check image transfer size and latency against Alpaca's `ImageReady` polling model.
- **Licence check:** libgphoto2 / python-gphoto2.

### Phase 1 — Live View + Settings
The Camera API with the first available backend: live view in Pilot, settings get/set, single capture and download.

### Phase 2 — Focus
Focus drive, browser focus metrics, the focus assistant, then live-view autofocus run by the Driver.

### Phase 3 — Alpaca Camera + Solver
The `ICameraV3` facade, passing ConformU and NINA/CCDciel/PINS connection tests. Captures feed the on-Pi solver (GOAL 3).

### Phase 4 — Second Backend
Add whichever of Polaris / gphoto2 wasn't first, so Polaris and OnStepX rigs get the same Pilot experience.

### Phase 5 — Sky Map, Gallery and Docs
Live view and captures on the sky map, captures added to the gallery, documentation of supported bodies and lenses, and the release-checklist ConformU entry.


## GOAL 3 - Plate-Solving (Driver and Browser)

**Goal:** Take a frame from the camera through the GOAL 2 Camera API (Polaris camera or a tethered camera), plate-solve it with one shared solver core on the Driver (Pi/Mini-PC/Polaris-hosted) or in the browser (portable rigs), and feed the result into the Driver's existing "Plate Solved/ASCOM" sync/correction pipeline in `control.py` (see `driver/control.py:1873`). End state: on-demand and periodic plate-solve/sync with no laptop, NINA or ASTAP. Periodic sync guiding runs on the Driver; portable MPA can run in the phone's browser.

**Priority (Polaris first):** the browser host comes first, for MPA without a MiniPC: Polaris frames via the GOAL 2 Camera API, solved in Pilot, synced into QUEST/MAC. The Driver host (sync guiding) follows. Both use the one shared core, so neither is throwaway.

**Benefits:** Accurate GOTO centering and drift-free tracking straight out of the Polaris itself — no laptop, NINA, or ASTAP required for a fully self-contained rig.

### Architecture decision: the Driver is authoritative; the browser is the portable host (Dec 2026)
- Sync guiding is a closed loop: capture, solve, sync, repeat every few minutes. It must keep running with no client connected (phone asleep, browser closed). So the **authoritative solver lives on the Driver side**, never only in Pilot.
- Images originate at the Polaris camera and reach the Pi over Wi-Fi anyway. Solving there avoids a second hop of full-size images to the phone.
- The Driver gets a **solver-provider abstraction**. Every provider returns the same result: WCS (centre, PA, scale), quality, provenance and timestamp. Each result feeds the existing sync path in `control.py`:
  1. **On-Pi hinted solver** (this item, Phases 1–3): **the plan of record.** It works on stock Polaris firmware and with non-Polaris cameras. Hinted solving using the Driver's own pointing, scale and roll is cheap enough for a Pi Zero 2W. Blind solving (tetra3/cedar style) is the fallback.
  2. **External solves** (existing): NINA/ASTAP/PINS solve and call Alpaca Sync. Keep this working unchanged.
  3. **Watch only, no dependency:** Ian Morgan's benro-polaris-firmware-patcher / OpenPolaris is adding Astrometry.net solving inside patched Polaris firmware. Issue #366 proposes a Polaris protocol command for an external Alpaca driver to trigger a solve and read RA/Dec/PA (draft PR #367). Related issues: #43, #225 (solver choice), #246 (solve in EXIF), #329 (apply solve as alignment). We don't depend on it or design around it. It needs patched firmware and is still unreleased work. The provider abstraction leaves room to add an adapter later if it matures and users adopt it. Meanwhile, compare notes on solver choice and Polaris image characteristics.
- Pilot *displays* every solve result (reticles, residuals, image placement on the sky map), whichever side produced it.
- **Portable solving in the browser (a real use case):** in a portable rig, the phone does the solving. Examples: the Polaris plus a phone, or the Driver running on the Polaris itself via the Mount Mischief Toolkit, with no Mini-PC or Pi. A phone has far more CPU than the Polaris or a Pi Zero 2W.
  - **Flow:** Pilot fetches the frame (GOAL 2 camera backend) → solves in a Web Worker → sends the result to the Driver as a sync. It enters the same `control.py` sync path, so it becomes a QUEST/MAC point.
  - **Scope:** portable MPA, Slew & Center, and imported images for Replay/gallery.
  - **Not covered:** sync guiding still needs the Driver-side solver, because it must run with no phone connected.
  - SkySafari 8 Pro already plate-solves imported and Alpaca-camera images on the phone, so this is expected, not exotic. Users report doing MPA this way with the Toolkit.
- **No duplicated work: one solver, two hosts.** The solver is written once as a portable core and built twice:
  - a Python extension for the Driver (PyO3; arm64/x86 wheels)
  - WASM in a Web Worker for Pilot

  Shared across both hosts:
  - **Algorithms:** star detection/centroiding, hinted matching, blind fallback and WCS fit, all in the one core.
  - **Catalog:** the same HEALPix star tiles the sky map streams (GOAL 4). The Driver reads them from disk; the browser has usually loaded them already.
  - **Interfaces:** one JSON schema for solve requests (image or centroids, hint, scale, roll) and results (WCS, quality, provenance, timestamp), used by both hosts and by the sync endpoint.
  - **Tests:** one test suite and set of reference frames (synthetic frames from the sky-map PSF renderer plus real Polaris/NINA frames), run against both builds.

  The only host-specific code is thin glue: fetching the image, calling the core, and posting the sync.
- **Do better than reuse alone:** the Driver knows the pointing hint to within about 1°, plus the focal length and the rotator angle. Pass these as hints to the solver to cut solve time and failures. Then fuse the solve into QUEST, rather than applying a raw sync. Solving alone is not where we differentiate. Using the result well is.

### Phase 0 — Risk Reduction Prototypes
- Image retrieval: extend the existing FILE (`771`) / STORAGE (`775`) handling in `polaris.py` (currently only logged, not downloaded) into an actual file transfer. Prototype standalone, measure latency and resolution of a still pulled from the Polaris.
- Solve engine choice: evaluate tetra3 (Apache-2.0, pure Python) vs cedar-solve/cedar-detect (faster, but cedar-detect is FSL-licensed) against our licensing/distribution needs. Also weigh a portable core (e.g. Rust, compiled to native arm64 for the Pi and to WASM for the browser) so the same solver can run in Alpaca Pilot if browser solving is ever needed. See GOAL 4, Plate-Solving Synergy. Decide before deeper integration.
- Solve database: build a star-pattern database sized to typical cameras used with the Polaris (a one-time generation step). Generate it from the same merged Gaia/Hipparcos/Pilot star catalog as the GOAL 4 Sky Map, so the map and the solver share one reference catalog. Confirm database file size and solve accuracy on real sample images, not synthetic ones. Explore whether ASTAP databases could be used.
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


## GOAL 4 - Sky Map

**Goal:** A GPU-rendered, star-accurate sky map inside Alpaca Pilot that serves as the common visual backdrop for the Atlas / Live / Replay views sketched in GOAL 6. It shows the sky exactly as the mount and camera see it: current pointing, target pointing, the camera frame rolled to its true orientation, and live or captured images laid on top of a real star field. The view moves smoothly and with momentum in whichever Pilot reference frame is active (Topocentric, Equatorial or Galactic).

**Benefits:** Framing, target selection and checking pointing all happen in one place, with no Stellarium or NINA framing assistant needed. A captured image can be checked against the real sky straight away, and the map gives the Plate-Solving (GOAL 3) and Camera (GOAL 2) goals somewhere to show their results.

### Requirements

**Data**
- Star catalog complete to about **mag 11**, with a real colour for each star. Built by merging the existing Pilot catalog (named stars, `C1 = 3`) with Gaia DR3. Gaia supplies faint-star completeness and BP–RP colour. Pilot, Hipparcos or the Yale BSC supply the brightest stars (Gaia saturates or leaves gaps below about G ≈ 3) and common names.
- The star field is fixed in the equatorial (ICRS/J2000) frame. Stars never move in the data. Only the view changes.
- DSOs come from the existing Pilot catalog (`catalog_*.json`: position, size `Sz`, type `C1`/`C2`, rating `Rt`), so the map and the Catalog page always agree.
- Constellation stick figures and IAU constellation boundaries.
- The star data is also the reference catalog for the on-Pi solver (GOAL 3): one build pipeline and one source of truth for both drawing and solving.

**Plate-Solving**
- Solving runs on **two hosts from one shared core** (GOAL 3, "one solver, two hosts"):
  - The Driver solves for sync guiding and anything that must run with no client connected.
  - The browser solves in portable rigs with no Pi/Mini-PC, and for imported images.
  - External NINA/ASTAP/PINS syncs continue to work.
  - Firmware-side solving (OpenPolaris) is watched, not depended on.
- The map *displays* every solve: the image placed by its WCS, the solved centre versus the mount's belief, and the residual vector. This holds whichever provider produced it.
- Browser solving covers portable rigs with no Pi/Mini-PC (portable MPA and Slew & Center) and imported images for Replay. It uses the same solver core as the Driver (GOAL 3, "one solver, two hosts").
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
- **Rendering** happens entirely in the browser; the Driver only serves the static star tiles. (Solving is the exception: it runs on the Driver or in the browser; see GOAL 3.)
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
- Reticles: the sensor rectangle as four great-circle arcs about the pointing, rolled by PA or rotator angle, with a crosshair. Blue for current and red for target, matching the colours in GOAL 6.
- Labels and picking: done on the CPU with a HEALPix spatial index over bright stars, DSOs and constellation centroids. Each frame, cull to the view, rank, take the top N and do greedy collision layout. Draw into a DOM or Canvas2D layer positioned from the projected coordinates. With a few dozen labels, this is simpler and sharper than SDF text on the GPU. Picking uses the same index (nearest in angle), so no GPU picking pass is needed.

**Plate-Solving Synergy**
- **Hinted solving first.** We nearly always know the rough pointing (mount/QUEST model, typically within a degree or so), the pixel scale and the roll (camera config and rotator). That turns solving into local matching:
  1. Take catalog stars from the HEALPix tiles around the hint. These are the same tile files the Sky Map streams, read from disk by the Driver.
  2. Project them gnomonically at the known scale.
  3. Match them to detected centroids with triangle/quad hashing and a small search over roll and offset.
  4. Least-squares fit a WCS (centre, PA, scale, optional SIP distortion), then verify.

  This needs only the render catalog, not a pattern database. It is cheap enough for the Pi Zero 2W, and runs on either host (GOAL 3).
- **Blind fallback.** When there is no hint, or the hint is wrong (after a sync failure or an unknown image), fall back to a tetra3-style pattern database built by the same `utility/` pipeline from the same stars. Size it to the FOV range of cameras used with the Polaris. It lives on the Driver's storage. The browser downloads it only if portable blind solving is needed, and caches it.
- **Star detection** (background estimation, peak finding, centroiding) is part of the shared Rust solver core, so the Driver and the browser use the same code.
- **Solver language.** Both the Driver (sync guiding) and the browser (portable MPA) need to solve, so write the core once in **Rust**:
  - PyO3 for the Driver
  - WASM for Pilot

  This avoids maintaining a Python solver and a TS solver in parallel. A Python prototype is still fine for Phase 0 algorithm work, but the production core is Rust.
- **Solution feeds everything.** Every Driver-side solve, from any provider, writes its WCS onto the image record (Replay placement) and feeds the same sync path as external ASCOM plate-solve syncs (`control.py`). The Driver pushes it to Pilot over the existing WebSocket stream for display.
- **Map as test harness.** The PSF star renderer can generate synthetic frames with known WCS, noise and seeing for solver unit tests. Real-image validation (GOAL 3, Phase 0) still applies.

**Pilot integration**
- `SkyMap.vue` component plus a `skymap` Pinia store holding view state, layer toggles, selection and follow mode.
- Reads `status` (pointing, `siderealtime`, `gpv`), `config` (site, sensor/focal length), `catalog` (DSOs) and `ui.coordFrame`.
- Emits Goto / Target / Sync through the existing device actions.
- Solar-system bodies (GOAL 6's "Orbit") are computed once per frame on the CPU and injected as a small dynamic buffer.

**Out of scope / stretch**
- HiPS or TOAST survey imagery (DSS/Mellinger) as a background layer.
- Atmospheric refraction and extinction.
- Ground/horizon *rendering* (photographic landscape). The horizon *mask* captured with the Polaris camera is in scope (GOAL 0, differentiator "Real horizon mask").
- Volumetric DSO rendering.

### Refinements (Dec 2026 review)
- **Licence constraint.** The project's distribution licence (Kickstarter backers) rules out embedding Stellarium Web Engine (AGPL; MLAstro Hub embeds it) or Aladin Lite (GPL-3). Use permissive components only:
  - three.js (MIT)
  - `astronomy-engine` (MIT) for precession/nutation, Sun, Moon and planets in the browser. Add a cross-check test against the Driver's `ephem` results.
  - Gaia (attribution)
  - Celestia Atlas (MIT; Touch N Stars' renderer) is worth evaluating as a base or reference before building our own. Confirm its licence and how well it fits gnomonic precision, mount overlays and WebGPU.
- **Beat Hub's map on mount truth, not on prettiness alone.** Hub = Stellarium Web + meridian + limits. Beyond that, Pilot adds:
  - limits and flip zones driven by the capabilities contract (GOAL 1)
  - zenith keyhole and field-rotation rate for alt-az
  - a slew-path preview with limit and cable-wrap checks before goto
  - a heatmap of QUEST/sync residuals
  - a solved-vs-believed pointing residual
  - a horizon mask captured with the Polaris camera
  - framing and panorama planning with the rotator at its true roll
  - AR phone pointing
- **Milky Way in Phase 1, not stretch.** A single all-sky texture (e.g. a Gaia sky map; check its CC licence) gives most of the visual quality for a few MB. Online HiPS cut-outs for DSO thumbnails and the Catalog details page stay an optional, cached extra.
- **Star depth by purpose.** G < 11 for drawing (default). An optional deep pack (G 12–13, about 3M–7M stars) stays on the Driver for hinted solving at long focal lengths, where a 0.5° field holds too few mag-11 stars. Phones never download it.
- **Smooth mount reticle.** Extrapolate pointing between status updates using position + velocity from the existing WebSocket stream (`stores/stream.ts` / `app_socket.py`). Otherwise the blue reticle jumps at the update rate.
- **Offline-first PWA.** A service worker caches the app shell and the streamed star tiles. The map must work with no internet in the field.
- **Code layout:**
  - `utility/sky_build/`: tiles, manifest and hashes
  - `pilot/src/sky/core/`: pure TS with no Vue or three.js; frames, time, projection, tile index, controller, picking, label layout
  - `pilot/src/sky/render/`: three.js
  - `pilot/src/sky/ui/`: `SkyMap.vue`, Pinia store, DOM labels
- **Tests.** Pilot has no tests today (`"test"` just echoes). Add vitest for `sky/core` from day one: frame conversions, projection round-trips, controller stepping, the `ephem` cross-check.

### Phase 0 — Risk Reduction Prototypes
- Device check: WebGPU vs WebGL2-fallback performance for about 1M instanced stars on the slowest target tablet or phone.
- Data size: build the G < 11 merge once. Measure tile sizes, completeness against Pilot's named stars, and how good the colours are.
- Controller feel: a standalone prototype of the quaternion + spring + momentum controller with transitions, compared side by side against color-sense before any overlays are built.
- Precision: confirm arcsecond placement at 0.5° FOV against a known plate-solved image.
- Hinted solve, phone: build the same core to WASM and solve the same frame in a Web Worker on a mid-range phone. Measure time, memory and bundle size.
- Hinted solve: a Python prototype on the Pi Zero 2W that solves a real Polaris/NINA frame from the mag ≤ 11 tiles given a 2° pointing hint. Measure time and memory alongside the running Driver, and compare its WCS with ASTAP on the same frame.
- Licence check: confirm the licences of Celestia Atlas, Stellarium constellation lines, the Milky Way texture and Gaia attribution.

### Phase 1 — Star Field + Controller
Tiled star loading, PSF rendering, custom projection, and the full controller in all three reference frames.

### Phase 2 — Pointing Overlays
Grids, current and target reticles, follow modes, and animated transitions to mount/target.

### Phase 3 — Catalog Overlays
Constellations, DSOs, top-N labels, and tap-to-select wired to Goto/Target.

### Phase 4 — Image Overlays
Captured images placed by WCS and Live Preview, solved on the Driver side by whichever provider is available (GOAL 3). Depends on GOAL 2 (camera) for a live source. NINA/ASTAP-solved images, and syncs arriving through Alpaca, can be shown in the meantime.

### Phase 5 — Dashboard Integration
Embed as the Atlas / Live / Replay backdrop from GOAL 6. Replay renders the sky at the capture time.

### Open Questions
- The draft said "mag -11". This plan assumes the intended faint limit is **+11**, since the brightest star (Sirius) is about −1.5. Confirm, and decide whether 11 is still right on phones given the download size.
- Should the Topocentric view draw a horizon or ground, and apply refraction near the horizon?
- Where does the image WCS come from before the Driver-side solver lands: mount pointing plus rotator only, or NINA/ASTAP syncs?
- Rust toolchain in the build (arm64/x86 wheels plus WASM): this is the cost of one shared solver core. Confirm CI can build both targets, and the WASM bundle size and load time on a phone.
- Is hinted-only solving enough, or is blind solving needed from day one? This decides whether the pattern database is needed early.
- Build our own renderer, or build on Celestia Atlas (MIT, used by Touch N Stars)? Decide after Phase 0.


## GOAL 5 - Shooting Modes, Sequencing and Mosaics

**Goal:** First, provide enough shooting modes in Pilot to replace the Benro app's own functions for Polaris users (astro tracking, capture runs, panoramas, timelapse), using the GOAL 2 camera and GOAL 3 solving. This replaces the app, not the firmware. Then, with the Driver controlling both the mount and the camera, take over the imaging sequence and mosaics too. Build a sequencer that is clearly better than the existing ones: simpler for the common night, and powerful when needed. Synthesise the best ideas from every major sequencer rather than cloning any one of them.

**Why:**
- Today the session hands off to NINA/PINS (see GOAL 0's boundary), so the user juggles two apps and two models of the mount.
- With the mount, camera, solver, sky map and gallery in one place, a sequence can be planned on the sky, framed with live view, and executed with mount-aware decisions:
  - meridian flip and limits
  - sync guiding
  - the Polaris rotator/pano workflow
- Results then flow straight into the gallery and target curation (GOAL 0, differentiator "Personal atlas and gallery").
- A user reports that PINS's sequencer is better than NINA's Advanced Sequencer. Verify this in the review.

**Status:** the Benro app replacement follows GOALs 2–4. The full sequencer is later; until then the GOAL 0 boundary stands for long sessions: NINA/PINS own the imaging session.

### Stage 1 — Benro App Replacement
- **Inventory the Benro app modes** (Photo, Pano, Focus, Timelapse, HDR, Astro, Video; the `_polaris_mode` switch) and decide which Pilot must cover, which it improves and which stay in the Benro app.
- **Astro capture runs:** N exposures at given settings with tracking, optional solve-and-sync between frames.
- **Panoramas and timelapse** driven from Pilot, building on the existing pano workflow and the Camera API.
- Keep the Benro app usable alongside Pilot (R16).

### Phase 0 — Review and Synthesis (full sequencer)
- **Review the major astrophotography sequencers:**
  - NINA (Simple and Advanced Sequencer, plus key plugins)
  - PINS / Touch N Stars sequence editor and Sequence Creator
  - Ekos Scheduler/Sequencer (KStars)
  - ASIAIR Plan and Autorun
  - Sequence Generator Pro
  - Voyager (incl. DragScript and RoboTarget)
  - CCDciel
  - the smart-telescope apps (Seestar, Dwarf), for simplicity benchmarks
- **Compare them on:**
  - time to set up a typical night
  - target/mosaic planning
  - conditions and triggers (meridian flip, refocus, altitude, twilight, weather/safety)
  - recovery from failure (clouds, lost solve, guiding loss)
  - multi-night/project tracking
  - flats/darks handling
  - visibility while running, on a phone
- **Write a "best of the best" design:** the features and interaction patterns worth taking, the pain points to avoid, and where mount/camera ownership enables something none of them can do.

### Candidate directions (to be validated by Phase 0)
- **Plan on the sky:** targets, mosaics and panoramas drawn and adjusted on the sky map (GOAL 4), with time windows from the Tonight planner and horizon mask.
- **Projects, not just sequences:** a target's goal (total integration per filter or mosaic panel) tracked across nights, with the sequencer filling the gaps automatically. Ties into gallery curation.
- **Simple by default:** a one-screen "image this tonight" flow for the common case, with advanced conditions and triggers by progressive disclosure.
- **Mount-aware execution:** uses the Driver's knowledge of limits, flips, pointing residuals, PEC and sync guiding, rather than treating the mount as a generic device.
- **Robust recovery:** clear, automatic handling of clouds, failed solves and dropped connections, with plain-language status on the phone.
- **Interop:** import/export with NINA/PINS sequences where practical, and continue to support handing the session to them.

### Open Questions
- Does this replace NINA/PINS for Polaris/OnStepX users, or remain a lighter-weight alternative alongside them?
- Should sequencing run on the Driver (survives the phone sleeping; the likely answer), with Pilot as editor and monitor?
- Guide-camera guiding and filter wheels/focusers: in scope, or still NINA/PINS territory?


## GOAL 6 - UX Rationalisation

**Timing:** not "later" as a whole. The **design system** (visual language, night palette, type, spacing, components, motion) and the **workflow model** (setup → … → pack up) start in parallel with the first sky-map and camera prototypes, because GOAL 0 requires the design system before the sky-map UI. The dashboard rationalisation below follows as the sky map (GOAL 4) and camera (GOAL 2) land.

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


## GOAL 7 - OnStepX Support (SAL-33 first)

**Goal:** Add OnStepX mounts, starting with the MLAstro SAL-33, as equipment in the GOAL 1 architecture (`equipment/onstepx/` + `equipment/sal33/`).
- The Driver acts as a **supervisor** over OnStepX's own closed-loop control.
- It talks to the mount through OnStepX's extended LX200 command set over USB, Wi-Fi and Bluetooth.
- This replaces the closed-source, Windows-only OnStepX ASCOM driver with a cross-platform Alpaca driver plus Pilot.

GOAL 1 owns the architecture; this goal owns everything OnStepX-specific.

**Status (Polaris first):** Phase 0 runs as a **background bench job** alongside the Polaris work. The SAL-33 equipment module follows GOAL 1 Phases 1–4.

**Benefits:** Universal Mount Compatibility. Enables Alpaca Pilot to control a broad range of mounts that support the extended LX200-compatible harmonic mounts (e.g., SAL-33, WD-20E, FG-17, AM5N, and others). 

**Refinements (Dec 2026 review):**

### Architecture: supervisor, not controller
The Driver has two layers, and they behave differently per mount:
- **Estimation layer (mount-agnostic, carries over):**
  - QUEST/MPA model fitting
  - Slew & Center corrections (ZLR/LGA/SGA)
  - sync-guiding residual handling
  - PEC drift learning
  - periodic-error analysis
  - the plate solver (GOAL 3)
  - logging and analysis pages
- **Actuation layer (per-mount adapter):**
  - **Polaris = controller.** The Polaris firmware is the weak link, so the Driver must close the loop itself: the 5 Hz PID, Kalman filter, coordinated speed control, synchronous control, motion planner and backlash take-up. Unchanged.
  - **OnStepX = supervisor.** OnStepX already closes the loop at step level (µs timing) with its own goto, tracking, pointing model, backlash, PEC and limits. The Driver does **not** run a control loop for it. It measures (plate solves, guiding residuals, axis read-back) and pushes corrections into the firmware's own mechanisms every few seconds to minutes. Nothing timing-critical runs on the Pi/Mini-PC, so a Pi Zero 2W is enough. If the Pi drops out, the mount keeps tracking with the last model and offsets.
- The mount adapter declares its **correction channels** in the capabilities contract (GOAL 1). The estimation layer picks a channel and never talks protocol directly. OnStepX channels:
  - pointing-model upload or coefficient write
  - sync
  - per-axis tracking-rate offsets
  - pulse guides
  - PEC table write
  - backlash settings

### Feature mapping to OnStepX (commands verified in OnStepX source, Dec 2026)
| Driver feature | OnStepX | Channel |
|---|---|---|
| QUEST / MPA | **Yes, extended** | OnStepX's own model fits index (ax1/ax2), polar alt/az, cone (doCor), polar-dec non-perpendicularity (pdCor), axis/tube flex (dfCor/tfCor) and drive-runout harmonics, a superset of QUEST's rigid rotation. Read/write coefficients with `:GX0n#` / `:SX0n,v#`, or upload star pairs (`:SX09,0#`, `:SX0A–E`, `:SX09,1#`) and let the firmware fit them. Save with `:AW#`. The firmware then applies the model to gotos and to compensated/dual-axis tracking (`:To#`, `:T2#`) without the Pi. **Our value:** automated alignment from many plate-solved points (no star naming, more points than the native `:A1–9`, robust fitting), then write the model. Keep QUEST as a cross-check and for alt-az. |
| Polar alignment readout | **Yes** | Read polar alt/az terms (`:GX02#`/`:GX03#`) after a solve-driven alignment, shown live on the sky map. Equivalent to TRITON's smart PA, but fed by plate solves. |
| MAC | **No** | Polaris head geometry (M2/M3 offsets, M2 scale). The EQ equivalents are already OnStepX model terms. |
| Slew & Center (ZLR/LGA/SGA) | **Yes** | Driver-side. Sync (`:CS#`) or pre-offset the goto target. |
| Sync guiding | **Yes (differentiator)** | Immediate offset as small pulses (`:Mgw/e/n/s nnnn#`). Learnt drift becomes persistent per-axis tracking-rate offsets `:SXTR,n#` / `:SXTD,n#` (arcsec per sidereal second; Dec refused on alt-az tangent-arm builds). Updated every few minutes. Note `:RA#`/`:RE#` are *guide rates*, not offsets. |
| PEC drift | **Yes** | Same mechanism: EMA drift rate → `:SXTR`/`:SXTD`. |
| PEC worm profile | **Partly** | OnStepX PEC is RA-only, 1 s per segment over the configured worm period (`:SXE7,n#`). The table is client-writable (`:WR n,v#`, read `:VR#`/`:Vr#`) and playback is enabled with `:$QZ+#`. No index sensor needed (virtual index). The Driver can *measure* periodic error from solves and guide logs (analysis notebooks) and upload the table. Harmonic-drive PE is messier than the Polaris worm's, and there is no Dec PEC. |
| Pulse guiding | **Pass-through** | `:Mg…`. Recommend USB rather than Wi-Fi when guiding. |
| Kalman | **No** | Read-back is exact (`:GX42/43#` degrees, `:GX44/45#` encoder counts). |
| PID, feed-forward, coordinated/synchronous speed control, motion planner | **No** | Done by the firmware. |
| Backlash compensation | **Settings only** | `:$BR/:$BD` (arcsec, read with `:%BR#`/`:%BD#`). The Driver may measure backlash from solves and set it. Harmonic drives are near zero. |
| Limits, flip, park, home | **Read/display/configure** | Horizon/overhead `:Gh/:Sh`, `:Go/:So`. Meridian limits `:GXE9/:GXEA`. Axis limits `:GXEe/w/C/D`. Pier side `:GX94#`. Auto-flip and preferred side `:SX95/:SX96`. Park `:hP/:hQ/:hR`. Home `:hC/:hF`. These feed the sky-map overlays and the capabilities contract. |
| Orbitals tracking | **Partly** | Lunar/solar/King rates are built in. Satellites and comets need periodic goto plus rate offsets refreshed about every second, the only faster loop. Defer. |
| Rotator, ZM2 | **No** | Polaris-specific. |

### Interface: the OnStepX extended command set (not generic LX200)
- Use OnStepX's LX200-extended protocol through a **dedicated OnStepX adapter**. The `:GX`/`:SX` extensions (model coefficients, raw axis angles, encoder counts, PEC buffer, limits/flip) are its only complete interface. Hub, TRITON and the OnStep ASCOM driver all use it.
- Rejected alternatives:
  - OnStep ASCOM driver: Windows-only, closed source.
  - INDI `lx200_OnStep`: adds an INDI server for no gain.
  - Smart Web Server HTTP: deprecated.
  - A custom OnStepX plugin/binary protocol: needs custom firmware, same objection as depending on patched Polaris firmware.
- Detect the firmware version and query build capabilities at connect time. Keep a plain Meade LX200 subset as a fallback adapter for other mounts.
- Transport: USB serial (CP2102) when guiding, TCP over Wi-Fi otherwise (ports 9996–9999), Bluetooth classic serial optional.
- Do not confuse this with GOAL 9, where the Driver *serves* LX200 to clients.

### Other refinements
- Implement as GOAL 1 equipment modules: `equipment/onstepx/` (comms + supervisor adapter), `equipment/sal33/` (defaults and pages), and later a thin generic-LX200 fallback module.
- Publish the **capabilities contract** (GOAL 1), including correction channels, so Pilot adapts its controls and sky-map overlays per mount.
- Feature parity with MLAstro Hub / TRITON, so OnStepX owners lose nothing by switching:
  - site, time and location checks
  - axis, horizon and meridian limits, with overlays on the sky map
  - park, home, and meridian-flip settings
  - slew rates and tracking rates
  - OnStep PEC record/playback
  - multi-star alignment, plus polar-alignment error readout
  - firmware version display (flashing stays with the vendor web flasher)
- Keep serving standard Alpaca (and LX200, GOAL 9) to NINA/PINS/ASIAIR, so the Driver sits transparently between the mount and every client.

### Phase 0 — Risk Reduction Prototypes
- Write the OnStepX comms suite **as the real Driver module** (`equipment/onstepx/comms/`): async, transport-agnostic (TCP, USB serial, BT), with typed command methods (position, goto, sync, abort, tracking and rate offsets, pulse guide, park/home, limits, model read/write, PEC table) and unit tests against a fake transport and recorded command transcripts. Only the minimal client is separate (e.g. `utility/onstepx_client.py`), a thin CLI that imports the comms module, so nothing from the prototype is thrown away. Use it to drive a real SAL-33 over WiFi (port 9999), USB and BT: connect, read RA/Dec and status, goto, sync, abort, tracking on/off, pulse guide, park. Confirm the extended commands needed against OnStepX docs and the `SAL_XB1` config (see `project/sal-33/`).
- Check OnStepX's command set for signed, finely adjustable per-axis rates, and measure command latency and position-readback rate over WiFi and USB. On the same night, compare guiding RMS and tracking smoothness for native tracking against Driver-guided rate streaming, to decide where Driver-guided mode is worth offering.
- Bench rig: an ESP32 board running OnStepX (no load) to test the protocol before touching a SAL-33.
- Rate offsets: confirm `:SXTR`/`:SXTD` apply smoothly and continuously, and how they interact with compensated/dual-axis tracking (`:To#`/`:T2#`). The firmware code that applies them has not been read yet.
- Model: find `ALIGN_MAX_NUM_STARS` in typical builds and the coefficient bounds (`Align.bounds.h`). Check that a Driver-fitted model written via `:SX0n` matches one fitted by the firmware from the same uploaded star pairs.
- Latency: command round-trip over Wi-Fi vs USB, and whether pulse-guide timing is acceptable over Wi-Fi.
- PEC: whether the virtual-index phase survives a power cycle on the SAL-33 (position memory) and whether a measured harmonic PE profile improves tracking.


## GOAL 8 - 360° Sky Awareness Camera (Insta360 X4) (later)

**Goal:** Add an Insta360 X4 (or similar 360° camera) as a situational-awareness sensor:
- capture the 360° horizon at the observing site
- stream live 360° view into the sky map (GOAL 4) to identify obstructions and clouds

It is aligned with tight camera integration (GOAL 2) but separate from it. GOAL 2 is the *imaging* camera; this camera's output feeds the sky map, the planner and sequencing decisions, not the image pipeline.

**Benefits:**
- A real horizon mask in a single shot.
- Obstructions and clouds seen in place on the sky map.
- A "clear-sky" check along the planned target path.
- Cloud alerts that NINA/PINS and our own sequencer (GOAL 5) can act on.

### Scope
1. **Horizon capture:** one 360° shot from the mount position, turned into a horizon mask (trees, buildings, roofline). It feeds:
   - the sky map's horizon
   - the Tonight planner ("visible from your yard")
   - warnings such as "target sets behind obstruction at 23:40"

   This is a quicker single-shot alternative to building the horizon mask from a Polaris pano (GOAL 0, differentiator "Real horizon mask").
2. **Live 360° on the sky map:** the stream projected onto the sky sphere around the observer, registered to true north and level, so obstructions and clouds appear in the real sky.
3. **Cloud detection:** classify sky vs cloud per region, shown as an overlay and as a clear-sky score along the current or planned target path.
4. **Expose to other apps:** an Alpaca **SafetyMonitor** and/or **ObservingConditions** device (cloud cover), so NINA, PINS and GOAL 5 can pause or skip on cloud.

### Architecture notes
- A separate equipment entry (GOAL 1): `equipment/insta360/` with its own `comms/`. It reuses the GOAL 2 Camera API concepts (capabilities, live view pass-through, capture), not the imaging-camera backend.
- Heavy processing (equirectangular reprojection, cloud classification) runs out of the control loop's process (GOAL 1 runtime rules). Simple reprojection for display can run on the GPU in Pilot.
- The horizon mask and captured 360° frames are stored through the persistence service with capture time and orientation, so Replay and the planner can use them.

### Phase 0 — Risk Reduction Prototypes
- **Control interface:** what the X4 exposes for remote capture and live preview (Insta360 SDK access and licence terms, Wi-Fi/HTTP control or not), and whether it runs from a Pi or Mini-PC.
- **Low-light check:** what the X4 actually sees at night. Can it see stars, moonlit cloud, or cloud under light pollution on a dark site? Live cloud detection may be limited to moonlit or light-polluted skies.
- **Orientation calibration:** register the 360° frame to true north and level using the sun or moon (daytime), bright stars or planets (night), or the Polaris compass.
- **Practicalities:** dew, power and mounting for a full night.

### Phases (outline)
1. Horizon capture → horizon mask on the sky map and in the planner.
2. Live 360° view registered on the sky map.
3. Cloud detection overlay and clear-sky score.
4. Alpaca SafetyMonitor/ObservingConditions device, and integration with GOAL 5 sequencing.


## GOAL 9 - Extend Client App support beyond Nina, CCDCiel and Stellarium
Consider supporting
* LX200 Protocol - for non Alpaca Clients eg all three Apps below suppport LX200.
* PINS: Pi N Stars - a modular astrophotography suite for Linux (github.com/nitr57/pins, MPL-2.0), designed to simplify and streamline image acquisition. It is a fork of N.I.N.A. aimed at the Raspberry Pi, with Touch N Stars as its UI. It supports ASCOM Alpaca and INDI and already lists OnStep mounts. Validate the Driver as an Alpaca mount under PINS, and check that TNS's mount, framing and TPPA pages work against it (see GOAL 0 for the complement boundary).
* AlpacaBridge (github.com/open-astro/AlpacaBridge) - noted only, no use or interop planned. A standalone C++ Alpaca server for cameras, filter wheels, focusers and more from many vendors (ZWO, QHY, ToupTek, Player One, Gemini...), Debian 13 arm64 only. Licence AGPL-3.0 with a vendor-SDK linking exception, so it is not embeddable in our backer-licensed Driver; it could only ever be used as a separate process over Alpaca HTTP. Possible personal use: in a PINS server to connect the Gemini Hub.
* Touch N Stars - a phone/tablet remote for NINA (needs the Advanced API plugin) and PINS. It inherits our mount through NINA/PINS, so no direct integration is needed. Confirm a good experience and document it.
* ASIAir -  the smart WiFi controller that fits in your pocket. Use your smartphone for infinite possibilities. Perfect for beginners and experts alike.
* StellaVita - an intelligent astrophotography controller that seamlessly manages cameras, mounts, focusers, filter wheels, and more


## GOAL 10 - PHD2 on the Raspberry Pi Zero 2W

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


## GOAL 11 - INDI Support for the Driver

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
