# MLAstro SAL-33 User Manual

29 Nov 2026 · Unofficial manual covering the SAL-33 mount and the P-200 pier extension. Live version: https://claude.ai/artifact/WCrvYSX6dLLhtwXhAuUCfi

## 1. Introduction

The MLAstro SAL-33 is a compact harmonic-drive (strain-wave) mount that runs official OnStepX firmware and works in equatorial or alt-az mode. This manual covers the mount head and the optional MLAstro P-200 pier extension, from unboxing to imaging.

What sets the SAL-33 apart:

- **Zero-Shift base:** you adjust polar alignment with the locking bolts already tight, so the alignment doesn't move when you lock up.
- **Physical RA brake:** the RA axis holds position with zero movement when power is lost.
- **Open and serviceable:** the firmware and pin map are open source, and the electronics are socketed so failed parts can be swapped without soldering.

This is an unofficial manual compiled from MLAstro's product pages, the Space Koala review video and the Cloudy Nights official thread (see Sources). MLAstro publishes no SAL-33 manual of its own. Where sources disagree, this manual says so, and MLAstro's current product page takes priority.

## 2. Safety

The main risks are overloading the gearbox bearing and an unbraked DEC axis dropping during firmware updates. Read these before first use.

- **Never exceed 29 kg total load,** counterweight included; this is MLAstro's hard limit and the warranty is void above it (on the forum MLAstro advises staying under 25 kg). The cross-roller bearing in each gearbox carries the whole system's weight and already runs near its limit. Adding counterweight to "compensate" for a heavy scope increases bearing load and can damage the mount permanently. The real limit is torque, so a long or bulky scope reaches it sooner than its weight suggests: check the load chart on MLAstro's product page against your scope's saddle-to-centre distance. The chart is calculated at latitude 0, and the allowable load falls as latitude rises. The built-in margin covers short knocks, not sustained overload. A scope beyond the chart's warranty-void line also voids the warranty: MLAstro's largest recommended scopes are a 130 mm refractor or an 11-inch reflector, and never a C14.
- **Stay inside the rated payload:** 15 kg visual without counterweight, 20 kg with a 5 kg counterweight. For imaging, use no more than about 75% of the allowable load in section 5 (the product page says about two-thirds). The same limits apply in alt-az mode.
- **Remove or support the scope before flashing firmware.** After a flash, the motors and drivers are briefly unpowered with no DEC brake. A falling load can back-drive the motor, and back-EMF can burn the driver. One user lost a driver this way.
- **Never flash SAL-33 firmware onto another device.** Other ESP32-based gear (one user bricked an SVbony SV241 Pro) is destroyed by it.
- **Solar observing:** always use a certified full-aperture solar filter or a dedicated solar telescope. Never look at or point an unfiltered scope at the Sun, including during a slew or goto.
- **Mind the tripod:** the whole rig must never be able to tip over. A heavy steel tripod is safer than a light carbon one.
- **Power:** use a 12 V DC supply only, centre positive. Check the plug is 5.5 × 2.1 mm before connecting.
- **Temperature:** rated for −20 °C to +50 °C ambient.

## 3. What's in the box

The SAL-33 ships as the mount head only, plus an Allen key for the adjusters. Everything else is bought separately.

**Included**

- [ ] SAL-33 mount head with the Zero-Shift alt-az base attached
- [ ] Allen key for adjusting the mount

**Not included, you will need**

| Item | Requirement | Source |
| --- | --- | --- |
| Power supply | 12 V DC, 3 A minimum (5 A recommended), 5.5 × 2.1 mm plug, centre positive | MLAstro sells one as an option |
| Tripod or pier | Top plate with a 3/8" centre thread or 3 × M6 holes (the ZWO AM5 pattern) | Any AM5-compatible tripod |
| USB cable | USB 2.0 Type-B, for computer control and firmware updates | Generic |

**Optional accessories**

| Item | Notes |
| --- | --- |
| P-200 pier extension | 200 mm tall, raises the mount so a long scope or camera clears the tripod legs (section 6) |
| 20 mm counterweight bar | Stainless steel, 220 mm, M12 × 1.75 thread; counterweights not sold by MLAstro (the ZWO bar also fits and is about 10 mm longer) |
| Smart Hand Controller | Plugs into the ST4 port; most users control the mount from a phone instead |
| Saddle knob riser kit | Needed for dovetails wider than about 90–100 mm |
| Tripod adapters | For Sky-Watcher EQ3/5/6/8, Celestron, iOptron, Meade, Losmandy and Astro-Physics tripods; custom adapters on request |
| Azimuth adjusting screws | Finer-thread retrofit kit for Batch 1 mounts; standard from Batch 2 |
| Robotic polar alignment kit | Planned retrofit with motorised azimuth, controlled over WiFi from N.I.N.A. or KStars; may lower the load limit |

The shipping box measures 33.5 × 33.5 × 19 cm.

## 4. Parts and controls

You adjust polar alignment at the Zero-Shift base and connect everything at the side panel; the two axes and the saddle carry the load.

![SAL-33 parts, schematic](images/sal33-parts.png)

The RA axis has a physical brake, so it holds position with power off. The DEC axis uses a back-EMF motor brake, which only works while the electronics are powered. The bubble level is on the front, and the BOOT button and ESP mode switch sit behind the front plate.

![Left side connection panel](images/sal33-side-panel.png)

The connections move with the mount, so leave cable slack for slews and meridian flips. The PoleMaster or iPolar provision is on the fixed side panel. There are no power or USB outputs on the mount or saddle, and none can be retrofitted, so run camera and accessory cables separately.

## 5. Specifications

Figures are from MLAstro's current product page unless marked. Dimensions, hole patterns and the latitude range are under Dimensions below; MLAstro doesn't publish an azimuth range.

**SAL-33 mount**

| Specification | Value |
| --- | --- |
| Mount type | Harmonic-drive equatorial / alt-az dual mode |
| Drive | Low-PE 17:100 harmonic gearboxes, RA and DEC |
| Motors and drivers | 48 mm NEMA 17 steppers, socketed TMC2209 drivers (forum) |
| Visual payload | 15 kg without counterweight, 20 kg with a 5 kg counterweight; the same in alt-az mode |
| Imaging payload | About two-thirds of visual, roughly 10–14 kg (the FAQ says about 70%, the load chart up to 75%) |
| Maximum total load | 29 kg including counterweight (official; warranty void above); forum advice 25 kg |
| Slew speed | Up to 4°/s, adjustable |
| Periodic error | Under 20″ peak to peak RA on a prototype with 14 kg; production target ±10″ (forum) |
| Brakes | Physical brake on RA, back-EMF brake on DEC |
| Pointing memory | Kept after a power cycle (FRAM) |
| Firmware | Official OnStepX hardware; firmware and pin map open source |
| Connectivity | USB 2.0 Type-B, WiFi (AP and station modes), Bluetooth (Android only), ST4 |
| Saddle | Dual Vixen / Losmandy |
| Tripod interface | 3/8" thread plus 3 × M6 holes (ZWO AM5 pattern) |
| Counterweight bar | 20 mm, M12 × 1.75 thread (optional) |
| Power | 12 V DC, 3 A minimum, 5 A recommended, 5.5 × 2.1 mm, centre positive; no power or USB outputs on the mount |
| Mount head weight | 5.3 kg (early reviews say 5.6 kg) |
| Build | CNC-machined aluminium, clear silver anodised |
| Operating temperature | −20 °C to +50 °C |
| Warranty | 1 year, limited |

**P-200 pier extension**

| Specification | Value |
| --- | --- |
| Height | 200 mm |
| Weight | 1.8 kg |
| Material | CNC-machined aluminium |
| Load rating | 80 kg (the mount and tripod limits still apply) |
| Fasteners | M6 screws under 20 mm long, socket or mushroom head, 4 mm Allen key (forum; not supplied) |
| Compatible with | SAL-33 and MLAstro One; fits a ZWO TC40 and Avalon T-POD directly |

### Allowable load

The allowable load falls as the scope gets bigger, because torque grows with the distance from the saddle to the scope's centre. Figures are MLAstro's official chart, in kg, for visual use at latitude 0 with the scope slightly unbalanced in DEC; use no more than 75% for imaging.

| Saddle to OTA centre (mm) | OTA diameter (mm) | No counterweight | 2.5 kg counterweight | 5 kg counterweight | Warranty void at (total) | Example OTA |
| --- | --- | --- | --- | --- | --- | --- |
| 50 | 100 | 17.4 | 20.0 | 23.0 | 29.0 |  |
| 78 | 156 | 15.0 | 17.1 | 20.0 | 26.0 | TOA-130NFB |
| 100 | 200 | 13.5 | 15.4 | 18.3 | 24.3 |  |
| 156 | 312 | 10.7 | 12.3 | 14.6 | 20.6 | C11 |
| 200 | 400 | 9.3 | 10.6 | 12.6 | 18.6 |  |
| 250 | 500 | 8.0 | 9.2 | 10.9 | 16.9 |  |

MLAstro tested a 14 kg TOA-130 without counterweight at under 0.7″ RMS guided.

### Dimensions

All figures are in millimetres, from MLAstro's official drawings (shown at the end of this section).

**SAL-33 mount**

| Dimension | Value |
| --- | --- |
| Head width (front view) | 108 |
| Head length (side view) | 184 |
| Overall height, head upright (latitude 90°) | 245 |
| Overall height, head horizontal (latitude 0°) | 182 |
| Overall length, head horizontal | 233 |
| Base edge to rear of head | 176 |
| Base diameter | Ø123 |
| Width across the azimuth knobs | 136 |
| Latitude adjustment | 0° to 90° |
| Tripod interface | 3 × M6 on a 60 mm pitch circle (120° apart), plus a 3/8-16 UNC centre thread |

**P-200 pier extension** (200 mm tall overall)

| Plate | Feature | Value |
| --- | --- | --- |
| Top (mount side) | Diameter and thickness | Ø123, 12 thick |
| Top | Mount bolts | 3 × M6 on a 60 mm pitch circle, 120° apart (matches the SAL-33 base) |
| Top | Through holes | 3 × Ø7 on the 60 mm pitch circle, between the M6 holes |
| Top | Accessory holes | 4 × M6, 103 apart horizontally and 98 apart vertically |
| Top | Centre | Ø11 hole in a Ø45 × 1.5 deep recess |
| Bottom (tripod side) | Diameter | Ø123 |
| Bottom | Centre thread | 3/8-16 UNC |
| Bottom | Through holes | 4 × Ø7 on a 70 mm pitch circle, 30° either side of the centre line |
| Bottom | Slots | Two 6.5 wide slots, from 30 to 51.5 out from centre (60 to 103 span) |
| Bottom | Other holes | On 60 mm and 44 mm pitch circles, for other tripod patterns |

**Official drawings** (MLAstro, from the SAL-33 and P-200 product pages)

![MLAstro SAL-33 overall dimensions](images/sal33-dimensions.png)

![MLAstro SAL-33 base drawing](images/sal33-base-drawing.png)

![MLAstro P-200 top plate](images/p200-top-plate.png)

![MLAstro P-200 bottom plate](images/p200-bottom-plate.png)

## 6. Assembly and setup

The rig builds up in four layers: tripod, P-200 (optional), mount head, then telescope. Do the mechanical setup with power off; the physical RA brake stops the axis swinging while you load it.

![Rig stack, tripod to telescope](images/sal33-rig-stack.png)

Fit the P-200 whenever a long scope, camera or counterweight could reach the tripod legs; on EQ3/EQ5 tripods it is required.

**Tripod and P-200**

1. Set the tripod on firm ground with the legs fully spread. Prefer a medium to heavy steel tripod; carbon tripods are lighter, tip more easily and vibrate more. MLAstro prefers a two-bolt top such as the iOptron CEM60/70 tripod over the EQ6's single centre bolt, because the EQ6's cast top plate may not be machined flat.
2. Fit the P-200 if a long scope, camera or counterweight could hit the tripod legs. Bolt it to the tripod top with M6 screws under 20 mm long (socket or mushroom head) using a 4 mm Allen key. Bolts are not supplied. Washers are optional and protect the plate from scratches.
    1. Sky-Watcher EQ3/EQ5 tripods have a fixed azimuth peg: it passes through the P-200 cutout, so the P-200 is required on these.
    2. Other tripods (EQ6, EQ8, Celestron, iOptron, Meade, Losmandy, Astro-Physics) need the matching MLAstro adapter under the P-200. The Sky-Watcher EQ6 adapter also works without the P-200. The Meade 2-inch adapter uses the tripod's six top-plate holes, so retract the centre rod first. The ZWO PE200 pier has no holes for the EQ6 adapter; owners have used a Starizona adapter instead.
3. Fit the mount head to the tripod or P-200 using the 3 × M6 holes. The 3/8" centre thread also works, but the three-screw fixing is more rigid.
4. Turn the base so the mount faces the celestial pole: true north in the northern hemisphere, true south in the southern hemisphere.
5. Level the mount using the bubble level on the front.

**Telescope and load**

1. Set rough latitude and azimuth with the adjusters before loading (section 7 covers fine alignment).
2. If you use a counterweight, screw the 20 mm bar into the DEC housing (M12 × 1.75) and add the weight. Keep the total load, counterweight included, under 29 kg and inside the allowable load table (section 5).
3. Slide the dovetail into the saddle (Vixen or Losmandy) and tighten both saddle knobs. Dovetails wider than about 90 mm need the riser kit.
4. Mount a guide scope side by side on a Losmandy dovetail. The PoleMaster holes are on the fixed part of the mount, not the moving part.
5. Don't balance the scope precisely. Harmonic gearboxes need a slight preload; MLAstro gives a workable imbalance range of about 2 to 22 N·m. The rig must never be able to tip over.
6. With the P-200 fitted, slew both axes slowly from the app through their full range and check the scope, camera and counterweight clear the legs.

**Cables and power**

1. All connections are on the left side of the mount and move with it, and there's no through-saddle cabling. Leave enough slack for a full meridian flip.
2. Plug in the 12 V supply (5.5 × 2.1 mm) and turn on the main power switch.
3. Connect USB Type-B to your computer if you will image or guide (section 7).

## 7. Operation

Control the mount from MLAstro Hub on a phone or PC, then hand it to your imaging software over USB. Use WiFi for setup and visual use, and USB for guiding, because WiFi latency can hurt guiding.

### Connecting

| Connection | How | Use it for |
| --- | --- | --- |
| WiFi (access point) | The mount broadcasts its own network at power-on; join it from your phone or PC | MLAstro Hub, planetarium apps, ASIAIR |
| WiFi (station) | Join the mount to your home or field network from the Hub | Same, without switching networks |
| USB 2.0 Type-B | Cable to the PC; Windows needs the CP210x driver | Imaging, guiding, firmware updates |
| Bluetooth | Android only; iPhones can't see the mount | MLAstro Hub on Android |
| ST4 | Guide camera or the Smart Hand Controller | Legacy guiding, hand controller |

**Windows setup:** install ASCOM Platform 7 (6.5 minimum), the Silicon Labs CP210x Universal Windows Driver and the OnStep ASCOM driver 1.0.43. Right-click the MLAstro Hub installer, choose Properties and tick **Unblock** before running it.

**Software that works:** any ASCOM app (N.I.N.A., SharpCap, PHD2), KStars/Ekos via INDI, and ZWO ASIAIR. For ASIAIR over WiFi, use port 9999 (9997–9998 also work). The old SmartWebServer at http://192.168.0.1 still works but is deprecated in favour of MLAstro Hub.

### Polar alignment (equatorial mode)

The Zero-Shift base lets you align with the locks tight, so the alignment doesn't move when you finish.

1. Tighten the altitude and azimuth locking bolts snugly, and leave them tight.
2. Start a software polar alignment: SharpCap, N.I.N.A. three-point, the ASIAIR routine, or a PoleMaster or iPolar fitted to the side-panel mount. There's no built-in polar scope.
3. Turn the altitude and azimuth adjusters with the Allen key until the routine shows you are aligned. The adjusters are screw-on pins; Batch 2 and later have finer-thread azimuth screws for finer control and better wind resistance.
4. Finish. Don't touch the locks.

Perfect alignment isn't essential: a small offset can make DEC guiding steadier. For daytime solar work, polar align the night before and leave the rig in place, or rough-align, goto the Sun with a filter fitted, and centre it using the adjusters.

### Alt-az mode

Set the mount upright, select **Alt-Az** in the configurator and power-cycle the mount. Align by levelling and syncing on one star, or do a 3–9 star alignment; you choose the stars by name. Gotos in alt-az are accurate enough to land objects in a 20 mm eyepiece at 1300 mm.

### Tracking, homing and parking

- Tracking does not start at power-on (Batch 2 and later). Enable it in the app, or issue a goto.
- Sidereal, solar and King rates are available; ASIAIR can switch between them.
- Home the mount and set park positions from the Hub or web interface. Slew and axis limits are set there too.
- Through ASCOM, MoveAxis accepts any sidereal multiplier (for example 3.2× sidereal), not just the six fixed rates SharpCap lists.
- Pointing is kept through a power cycle, as long as the mount isn't moved while off.
- The anti-cable-snag option only makes the meridian flip longer; it doesn't block it.

### Guiding

A harmonic mount must be guided for long exposures; even 30 s unguided is hard. Starting points for PHD2:

1. Run the calibration assistant, enable multi-star guiding and tick **Assume DEC orthogonality to RA**.
2. Enable **predictive PEC** on RA. It takes about two cycles (about 900 s) to learn, then use about 100% predictive weight. A fixed PEC table doesn't suit harmonic drives, because their PE changes from cycle to cycle.
3. Start with a minimum move of 0.25–0.35″ and 50–70% aggressiveness, raising it for heavy rigs.
4. Use 1–1.5 s guide exposures in poor seeing; 0.5 s only in steady seeing.

Expect under 1″ RMS in calm conditions; users report 0.3–0.7″. ASIAIR may report a lower RMS than PHD2 for the same guiding. Keep focal length under about 1000 mm for long-exposure deep-sky work. That isn't a hard limit, and it doesn't apply to solar or planetary imaging.

### Firmware updates

1. **Remove the telescope, or balance it and be ready to catch it.** The DEC axis is briefly unpowered and unbraked after a flash.
2. Check your current version on the last line of **Config** in MLAstro Hub. If it works, you can stay on it, though version 10.27.p (mid-2026) was flagged as an important update.
3. Connect the mount by USB and open https://test.mlastro.com in Chrome or Edge. On Windows, install the CP210x driver first.
4. Select the SAL-33 (it shows as a CP2102 port) and flash. It takes about 2 minutes.
5. If you get a "hold BOOT" error, try another computer, or hold the BOOT button under the front plate while flashing.

## 8. Care and maintenance

The SAL-33 needs little routine care; MLAstro publishes no lubrication or service schedule. Most of the work is keeping it dry and clean and swapping parts if one fails.

- **Cleaning:** wipe the anodised aluminium with a soft dry cloth. The clear silver finish hides scratches and reflects heat, which helps keep ground seeing down for solar work.
- **Moisture and salt air:** let the mount dry indoors before packing it away after dewy, humid or coastal sessions.
- **Cold:** the mount is rated to −20 °C and has been used at −15 °C without trouble. Some Batch 2 units had a capacitor fault in the cold; MLAstro covers this beyond the warranty, so email them if affected. With heavy loads or in cold weather, reduce the goto speed or raise the motor current.
- **Transport and storage:** remove the telescope and counterweight first. The mount head detaches from the Zero-Shift base by removing four screws.
- **User servicing:** the mainboard, drivers, motors and brakes are socketed and can be swapped with basic tools, no soldering. Opening the front plate gives access to the BOOT button and the ESP mode switch.
- **Firmware:** you don't have to update if your version works. Flashing modified firmware that bricks the mount voids the warranty.

## 9. Troubleshooting

Most reported problems were fixed by a firmware update or a settings change.

| Problem | Likely cause | Fix |
| --- | --- | --- |
| Pointing goes wrong after the scope crosses the meridian (often during polar alignment) | Older firmware thought a meridian flip had already happened | Update the firmware (fixed December 2025) |
| Mount doesn't track after power-on | Batch 2 and later don't auto-track | Enable tracking in the app, or issue a goto |
| WiFi network missing or unreachable | WiFi firmware lost or corrupted | Open the front plate, set the board switch to ESP8266/SWS, flash the SWS commercial release from https://test.mlastro.com in Chrome over USB, set the switch back to ESP32/OnStepX and restart |
| Firmware flasher shows "hold BOOT" | Flasher or USB issue | Try another computer, or hold the BOOT button under the front plate while flashing |
| Windows doesn't see the mount on USB | Missing driver | Install the Silicon Labs CP210x Universal Windows Driver |
| MLAstro Hub won't run on Windows | Downloaded file is blocked | Right-click the .exe, Properties, tick Unblock |
| iPhone can't find the mount over Bluetooth | Bluetooth is Android only | Use WiFi on iPhone |
| Guiding spikes or poor RMS over WiFi | WiFi latency | Guide over USB |
| Guiding poor in wind | Rig surface area (dew shields, long tubes) | Shelter the rig, shorten exposures, or use a heavier tripod |
| Wrong time in ASIAIR | ASIAIR daylight-saving bug | Set the time zone manually in ASIAIR |
| Mount fails in deep cold (Batch 2) | Capacitor fault | Email MLAstro; covered beyond warranty |
| Scope drops and driver fails after a firmware update | DEC unpowered and unbraked after flashing | Prevent it: remove or support the scope before flashing; driver is a socketed replacement part |
| Scope or counterweight hits the tripod legs | Not enough clearance | Fit the P-200 pier extension |

## 10. Controller pin map

The SAL-33 controller is an ESP32 board running OnStepX with the **SAL_XB1** pin map, which MLAstro publishes with its open-source firmware. The drawing places those assignments on Espressif's standard ESP32-DevKitC V4 38-pin header. MLAstro's own board may lay the pins out differently, so treat the header positions as a reference and the GPIO numbers as authoritative.

![SAL-33 controller pin map on the ESP32 38-pin reference header](images/sal33-esp32-pinmap.png)

**Firmware configuration (Config.h)**

| Setting | RA (axis 1) | DEC (axis 2) |
| --- | --- | --- |
| Driver | TMC2209, UART address 0 | TMC2209, UART address 1 |
| Step / direction GPIO | 18 / 19 | 27 / 26 |
| Run / hold current | 1400 / 1000 mA | 1300 / 1000 mA |
| Microsteps, tracking / goto | 64 / 16 | 64 / 16 |
| Steps per degree | 10,773.33 | 10,773.33 |
| Direction reversed | Yes | Yes |
| Travel limits | ±180° hour angle | ±90° declination |

Other settings: mount type GEM; TMC2209 UART on Serial1 at 460,800 baud (TX GPIO4, RX GPIO39); runtime memory in an MB85RC64 FRAM and time from a DS3231 clock, both on I2C (SDA GPIO21, SCL GPIO22); ST4 interface and hand-controller mode on; base slew rate 2°/s; Bluetooth radio on the ESP32. Limit, park and PEC sensing are off. With 1.8° motors at 64 microsteps, 10,773.33 steps per degree implies an overall reduction of about 303:1 per axis.

Sources: [Pins.SAL_XB1.h](https://github.com/minhlead/MLAstro-SAL-33/blob/HEAD/src/pinmaps/Pins.SAL_XB1.h) and [Config.h](https://github.com/minhlead/MLAstro-SAL-33/blob/HEAD/Config.h) in MLAstro's firmware repo; header layout from [Espressif's ESP32-DevKitC V4 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html). The repo's Config.h may differ from the firmware shipped on your mount; check your version in MLAstro Hub.

## 11. Support and sources

MLAstro sells direct and supports owners by email, with a 1-year limited warranty on manufacturing faults. Forwarding warehouses in the US, UK, France and Australia mean you only pay domestic shipping for a warranty return.

- **Email:** trong.minh@mlastro.com
- **Contact form:** [mlastro.com/contact](https://mlastro.com/contact/)
- **Downloads (MLAstro Hub, drivers, firmware links):** [mlastro.web.app](https://mlastro.web.app/)
- **Firmware flasher:** [test.mlastro.com](https://test.mlastro.com/)
- **Firmware source:** GitHub, minhlead/MLAstro-SAL-33
- **Warranty and returns:** [policy page](https://mlastro.com/waranty-return-and-refund-policy/)

**Sources**

- [MLAstro SAL-33 product page](https://mlastro.com/product/mlastro-sal-33/): specifications, FAQ, software links
- [MLAstro P-200 & P-30 page](https://mlastro.com/mlastro-p-200): pier extension specs and tripod compatibility
- [MLAstro 20 mm counterweight bar](https://mlastro.com/sal-33-counterweight-bar)
- [MLAstro Hub downloads](https://mlastro.web.app/)
- [The Space Koala SAL-33 review video](https://www.youtube.com/watch?v=ZqNyJDjpo1k) ([article page](https://www.thespacekoala.com/video/the-mount-with-the-best-polar-alignment-system-yet-mlastro-sal-33)): box contents, ports, Zero-Shift use, firmware update, field testing
- [Scopetrader SAL-33 announcement](https://scopetrader.com/new-harmonic-drive-mount-from-mlastro:-the-sal-33/)
- [Cloudy Nights official SAL-33 thread](https://www.cloudynights.com/forums/topic/974626-mlastro-sal-33-official-thread/), pages 1–49, via the owner's own summary ([MLAstro_SAL-33_Forum_Notes.md](MLAstro_SAL-33_Forum_Notes.md)): load limits, firmware, connectivity, guiding and tripod advice (marked "forum" in section 5)
