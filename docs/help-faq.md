# Frequently Asked Questions

## Buying a Polaris

### Q1 - Is the Polaris Right for Me?
The Benro Polaris is unusual: a compact three-axis mount that runs on a photo tripod and handles landscape photography, panoramas, time-lapse and astrophotography. With the Alpaca Driver it becomes a capable astro mount. Whether it's right for you depends on what you want to image and how you like to work.

**Reasons to choose a Polaris**

- **Very compact and portable.** It's small and light, with no counterweight or wedge, so it's easy to carry to a dark site or travel with.
- **Built-in battery.** The Polaris has an internal rechargeable battery that runs the mount for a night's imaging, so it doesn't need an external power source or a power cable to the mount. It charges over USB, and can also run from a USB power bank if needed. You'll still need power for your camera and MiniPC.
- **Cabling through the head.** The USB-C charging port is on the base, so a power cable doesn't move with the mount. The main body has its own USB-C port for camera data, cabled through the head, so the camera connects close to where it sits. This keeps cables short and less likely to snag or tug as the axes turn.
- **Excellent build quality.** The mount is solidly made and well finished, and feels like a premium product.
- **Strong payload for its weight.** Benro rates it at 7 kg. Camera, lens and accessories up to about 4.4 kg have been tested with good tracking (see [B5 - Heaviest Load?](#q14---heaviest-load)).
- **Hands-free alignment.** Multi-point alignment measures how the mount is set up, then levels it and corrects for polar, boresight and cone error. There's no wedge to adjust by hand for polar alignment (see [Multi-Point Alignment](./initial-setup.md#multi-point-alignment)). Equatorial mounts can be polar aligned hands-free too, by adding a Robotic Polar Alignment (RPA) unit, but this adds cost and weight.
- **Reuse your camera lenses.** The same camera and lenses work for both everyday photography and astrophotography, so you don't need to buy a telescope to get started.
- **Built-in rotation for framing.** The Polaris's third axis turns the camera around its line of sight, and the driver controls it as a standard ASCOM rotator. You can set the rotation angle to compose your shot from Alpaca Pilot, NINA or Stellarium without extra equipment such as a Camera Angle Adjuster (CAA) (see [Alpaca Rotator](./ref-control.md#alpaca-rotator)).
- **One mount, many uses.** The same mount captures astro landscapes and panoramas ([Panoramas](./img-panoramas.md)), deep-sky objects ([Deep-Sky Imaging](./img-dso.md)), planets ([Planetary Imaging](./img-planetary.md)) and satellites ([Satellite Imaging](./img-satellite.md)). Its third axis turns the camera to frame a target or follow field rotation.
- **Open and expandable.** The open-source Alpaca Driver works with standard astronomy software such as NINA, PHD2, Stellarium, CCDciel and SkySafari, and its API is open for your own tools. You aren't tied to one brand of camera or software.
- **Advanced features.** The driver adds multi-point alignment, plate solving, autofocus, pulse and sync guiding, PID motor control, periodic error correction, smart gotos, a deep-sky catalog, orbital tracking and mosaic planning (see [Features](./index.md#features)).
- **Proven results.** Users capture guided deep-sky exposures of up to 300 seconds, and images at equivalent focal lengths up to 2720mm (see [B2 - Longest Focal Length?](#q11---longest-focal-length)).
- **A good step up from a tracker.** If you have a simple star tracker, the Polaris adds goto, plate solving and automated sequences without the bulk of a large equatorial mount.
- **Thoroughly documented.** The Alpaca Driver's searchable online documentation covers installation, step-by-step imaging guides, troubleshooting and in-depth reference material, backed by video tutorials. Few mounts, if any, are documented in as much detail (see [Getting Started](./getting-started.md)).
- **Community.** An active [Discord](https://discord.gg/GVTwNmpBpE) community shares setups, results and help.

**Reasons to consider something else**

- **Benro's own app is limited for deep-sky.** It's fine for wide-field photography, but serious deep-sky imaging needs the Alpaca Driver running on a PC or MiniPC, plus software such as NINA (see [A5 - Why a PC or MiniPC?](#q6---why-a-pc-or-minipc)). This takes some time to set up and learn.
- **Manufacturer support.** The Alpaca Driver is a community project, not a Benro product. Check Benro's current support and firmware updates in your region before you buy.
- **Heavier telescopes.** For large telescopes, or payloads well beyond about 5 kg, a strain wave or equatorial mount will carry the load more easily. With heavy lenses the Polaris needs care with balance (see [Payload Slip on M2](./use-pulse-guiding.md#payload-slip-on-m2)).
- **Very long focal lengths.** Long focal lengths are possible, but they need guiding and careful setup. If you mainly image small galaxies at long focal lengths, a dedicated astro mount may be easier.
- **Near the zenith.** The Polaris can't point above an altitude of 81.5°.
- **Price.** Compare it with the growing range of star trackers, compact strain wave mounts and smart telescopes, especially if you only want deep-sky imaging and won't use the Polaris's photography features.

**Compared with other options**

| | Benro Polaris + Alpaca | Star tracker | Strain wave mount | Smart telescope |
|---|---|---|---|---|
| **Examples** | Benro Polaris Astro Edition | Sky-Watcher Star Adventurer 2i, iOptron SkyGuider Pro, Move Shoot Move Nomad | ZWO AM3 or AM5, MLAstro Trinity, SAL-33, Proxisky UMi 17, Astrophilos AP-11 | ZWO Seestar S50, Dwarflab DWARF 3, Vaonis Vespera, Unistellar eQuinox |
| **Best for** | One portable mount for photography and astrophotography | Wide-field astro and astro landscapes on a budget | Dedicated deep-sky imaging with heavier gear | Easy deep-sky viewing and imaging with little setup |
| **Payload** | Cameras, lenses and small telescopes, up to about 4-5 kg in practice | Cameras and short to medium lenses, with a counterweight for heavier ones | Heavier telescopes and accessories | Built-in telescope and camera only |
| **Mount weight** | About 1.5 kg, rated for 7 kg | About 1.7 kg, rated for about 5 kg | About 3.5-5 kg, rated for 7.5-13 kg without counterweight | About 2.5-3 kg, including the telescope and camera |
| **Power** | Internal rechargeable battery, so no external power source needed. Charges over USB | Usually an internal battery or AA batteries | Usually needs an external 12 V supply, such as a power station or battery | Internal rechargeable battery |
| **Weight to carry** | Very light, on a photo tripod | Very light, on a photo tripod, plus a counterweight for heavier lenses | Heavier, and usually needs a sturdy astro tripod | Light, all in one unit |
| **Equipment choice** | Your own cameras, lenses, focusers and guide scopes | Your own cameras and lenses | Your own telescopes, cameras and accessories | Fixed: can't change the lens, camera or focal length |
| **Software** | Open: Alpaca Driver with NINA, PHD2, Stellarium and more | None needed: no goto, so you find and frame targets by hand | Open: usually ASCOM, INDI or ASIAIR | Mainly the maker's own app. Some, such as the Seestar, also support ASCOM Alpaca for NINA |
| **Photography uses** | Panoramas, astro landscapes, time-lapse, satellites | Astro landscapes, some time-lapse | Astro only | Mainly astro. Some have a basic scenery mode at their fixed focal length |
| **Setup and learning** | Moderate: needs a MiniPC and imaging software | Easy to start, but manual polar alignment and pointing each night | Moderate: needs a PC or controller and imaging software | Easy: phone app, mostly automatic |
| **Expandable** | Yes, through the open driver and standard software | Limited: some support guiding, but no goto or plate solving | Yes, through standard software | Limited to what the maker adds |

**In short:** choose the Polaris if you want one light, portable mount for both photography and astrophotography, and you're happy to run the Alpaca Driver on a MiniPC, Mac or Raspberry Pi. Consider a star tracker if you mainly shoot wide-field and want the lightest, cheapest option, and don't need goto or automation. Consider a strain wave mount if you only want deep-sky imaging and plan to use a heavier telescope. Consider a smart telescope if you want the simplest setup and don't mind fixed optics you can't change or expand. If you're unsure, ask on the Discord, or on independent forums such as Stargazers Lounge or Cloudy Nights.

## Alpaca Driver

### Q2 - Is Alpaca a Device?
No. Alpaca is an astronomy standard, a kind of universal language that lets astronomy apps and devices communicate. The **Alpaca Driver** is a Python-based program that acts as a translator between your Benro Polaris and other Alpaca-compatible software.

### Q3 - Runs on the Polaris?
Experimentally, yes. Normally the Driver runs on a separate device, like a mini-PC, Laptop, MacBook, Raspberry Pi, or Desktop, that connects to the Polaris via Wi-Fi. This keeps the Polaris firmware untouched while allowing more powerful processing and flexibility.

The community project [Mount Mischief Toolkit](https://github.com/jmtanous/mount-mischief-toolkit-source) offers another option. It's an Android app that installs the Alpaca Driver and Pilot onto the Polaris's own SD card, then starts and monitors it from your phone. It doesn't modify the Polaris firmware.

- **Experimental.** It's an early prerelease. Its testing so far covers installing, starting and stopping the Driver, not tracking or pointing accuracy.
- **Independent.** It isn't part of the Alpaca Driver project and isn't affiliated with Benro. Use it at your own risk, and ask its author for support.
- **Limited processing.** The Polaris has a small ARM processor. For plate solving, autofocus and imaging with NINA, you'll still need a PC or MiniPC.

For reliable astrophotography, running the Driver on a MiniPC remains the recommended setup.

### Q4 - On a Phone or iPad?
Not directly. The Driver requires a Python runtime and continuous background processing, something mobile platforms like iOS and Android don’t reliably support due to battery-saving restrictions. Even the current Polaris app struggles with power drain during extended use.

However, you can still use your phone or tablet to **control** the system remotely:

- Use the **Alpaca Pilot App** via any modern browser (Chrome, Safari, Firefox, Edge) on mobile or tablet.
- Use **Stellarium PLUS** (iOS/Android) to control the Polaris via SynScan protocol.
- Use **Remote Desktop** apps to control your mini-PC from a phone or tablet and operate tools like NINA."

### Q5 - On macOS?
Yes. The Alpaca Driver runs natively on macOS and is a fully supported platform. However, some companion applications have platform-specific limitations:

- NINA (for plate-solving, sequencing, autofocus) is Windows-only. A similar application called CCDciel can be used on macOS.
- Stellarium PLUS is available as a mobile app for iOS and Android

If you're using macOS, you can run the Driver directly and pair it with Stellarium Desktop or other Alpaca-compatible tools. 

### Q6 - Why a PC or MiniPC?
The Alpaca Driver maintains real-time communication with the Polaris and exposes multiple control interfaces, including Alpaca, SynScan, HTTP, WebSockets, and Bluetooth. It also supports advanced features including plate-solving (via Nina/ASTAP), extended image sequencing (via Nina), QUEST modeling, Orbital tracking, PID-based motion control.  

These capabilities require:

- Persistent background processing without interruption 
- Concurrent handling of multiple communication stacks
- Real-time processing for time critical tasks
- Sufficient CPU and memory resources to support compute-intensive tasks
- Sufficient file storage for long imaging sessions

Mobile devices, while convenient, aren’t designed for this kind of sustained workload. A mini-PC offers the stability, performance, and flexibility needed.

### Q7 - Better Mobile Support?
Possibly. There are promising directions:

- Embedding the Driver into Polaris firmware 
- Potentially exploring lightweight plate-solving on mobile devices

There is an open feature request to patch the Polaris firmware and embed the Driver directly into the device. While technically feasible, it’s a complex effort with firmware risks and IP concerns. It’s tracked as issue #33: Patch Polaris firmware to run Alpaca natively, but not planned for V2.0.

For now, the best experience comes from pairing the Polaris with a mini-PC and using mobile devices as remote interfaces.

### Q8 - Usage Analytics?
From v2.2, Alpaca Pilot can send anonymous usage analytics (Google Analytics) to help plan improvements, such as which pages to develop further and which languages to translate into first. It is on by default, and you can turn it off at any time.

- **What is sent:** the name of each Pilot page you open (e.g. Dashboard or Catalog), the Pilot and Driver versions, and the general information every website visit sends, such as browser type, screen size and approximate country.
- **What is not sent:** your Driver's network address or hostname, your observing location, your equipment, your settings or your images. Pages are reported against a placeholder address rather than your own.
- **Offline:** nothing is sent when the browser has no internet connection, such as at a dark site.
- **To turn it off:** on the **Connect** page, open **Network Services**, turn off **Send Anonymous Usage Analytics** and select **Save**. Pilot stops sending straight away. You can also set `enable_analytics = false` in the [Configuration](./ref-config.md).

The online documentation also uses Google Analytics to count page views.

### Q9 - Where to Get Help?
Join the Alpaca Benro Polaris community on [Discord](https://discord.gg/GVTwNmpBpE). It's the quickest place to ask questions, get help with setup and share your results.


## Benro Polaris

### Q10 - Deep-Sky Imaging?
Yes, you can definitely use the Benro Polaris for deep-sky photography, but there are limitations! As an Alt/Az mount without auto-guiding, you're limited to relatively short exposures to avoid star trails. However, by combining a good camera, a longer lens (up to 800mm), and the advanced features unlocked by the Alpaca Driver and software like Nina, you can capture stunning images of deep-sky objects. 

Think of it this way: 

* Shorter Exposures are Key: Because the Benro Polaris isn't an equatorial mount, you need to keep your exposures short to prevent star trails.
* Stacking is Your Friend: To compensate for shorter exposures and capture fainter details, you'll use image stacking techniques. Nina can help you capture sequences of images that you'll combine later during processing.
* Software Enhances Hardware: The Alpaca Driver unlocks features like plate-solving and precise target centering, significantly improving your results.

### Q11 - Longest Focal Length?
The maximum focal length you can effectively use with the Benro Polaris for astrophotography depends on factors like your camera, lens, the accuracy of your polar alignment, and even environmental conditions.

Here's some results from the Beta Testers:

* **800mm**: One user successfully captured deep-sky images using an 800mm lens and exposures of 20 seconds. Stacking around 180 images resulted in a high-quality, hour-long exposure. 
* **2720mm**: Another user, pushed the limits further, achieving impressive results at an equivalent focal length of 2720mm by combining an EF 400mm lens, a 2x extender, a MiniCAM8 IMX 585 camera and a guide camera, taking 120s images of NGC 1970 The Thorny Blue Rose Nebula. This demonstrates the Benro Polaris's potential for longer focal lengths with the right equipment and settings. 
  
Keep in mind that longer focal lengths amplify any tracking errors, making precise polar alignment and potentially shorter exposures crucial.

### Q12 - Better Aiming?
Yes, the Benro Polaris often exhibits consistent aiming inaccuracies, especially after re-engaging sidereal tracking post-slewing. The Alpaca Driver V2.2 dramatically enhances mount accuracy, stability and responsiveness. The new PID Motion control eliminates backlash compensation, improves aiming accuracy, manages acceleration profiles, and support real-time redirection.

### Q13 - Better Tracking?
Yes, significantly. Alpaca V2.2 introduces major improvements to tracking precision and capabilities. Key improvements include

- **PID Motion Control:** The Driver features a real-time PID-based motion controller that replaces the native Polaris firmware, delivering smoother tracking, faster recovery from disturbances.
- **Plate-Solving:** By integrating with tools like ASTAP and NINA, the Driver enables precise target acquisition and automatic centering, correcting for mount misalignment.
- **Multi-Point Alignment:** The Driver supports QUEST modeling, allowing users to build a multi-point sky model that compensates for polar misalignment, cone error, and mount flexure.
- **Pulse-Guiding:** ASCOM Alpaca pulse-guiding support enables real-time corrections from guiding software like PHD2, improving long-exposure tracking accuracy and eliminating drift.
- **Periodic Error Correction:** Designed specifically for the Benro Polaris's three independant motors.
- **Orbital Tracking:** The Driver can track over 32,000 satellites, planets, and moons using real-time TLE data, updating mount setpoints every 200 ms for accurate tracking of fast-moving or dynamic targets.

### Q14 - Heaviest Load?
The Benro USA website claims that the Astro version of the Polaris can support a **payload of 7 kg** (15.4 lb). An impressive capacity for such a compact mount, especially without a counterweight. Benro’s Polaris marketing brochure also specifies a torsional capacity of 70 kgf·cm. This is a measure of torque, equivalent to the following loads at different distances from the axis of rotation:

- **70 kgf at 1 cm**
- **7 kgf at 10 cm**
- **1.75 kgf at 40 cm**

These figures illustrate how the same torque can be produced by different loads acting at different distances.

I have tested the performance of the Polaris with my rig up to around 4.4kg (Canon R5, RF 800mm lens, Dew Heater, Mini-PC, Gemini Focuser, ArcaSwiss Mounting Bar, Svbony 50mm Guide Scope, Touptek GPM462M Guide Camera). The Polaris seems to easily handle this load and performs sidereal tracking well. 

## NINA
### Q15 - Sharing Camera USB?
You don't need to connect your camera to both Nina and the Benro Polaris App simultaneously. Choose one or the other. Once you've set up your mount, Nina can handle all imaging functions, including:

* Autofocus
* Plate Solving
* Framing
* Image Sequencing

After capturing your images in Nina, you can always disconnect your camera and go back to using the BP App if needed.

### Q16 - Camera to Polaris?
When using Nina or CCDciel for imaging, you don't need to keep your camera plugged into the Benro Polaris. Once the mount is set up, connect your camera directly to the mini-PC running Nina via USB.

Nina takes over. Focusing: Using your camera's lens autofocus motor or an external focuser. Plate Solving: To confirm and correct the Benro Polaris's pointing. Image Capture: Taking sequences of light, dark, bias, and flat frames.

### Q17 - Camera SD Card?
No, Nina doesn't directly access the images stored on your camera's SD card. Instead, it communicates directly with the camera through the USB cable using either a native camera driver (for supported Canon and Nikon cameras) or an ASCOM camera driver (for Sony and other camera models). 

This direct communication allows Nina to 

* Control camera settings
* Capture images
* Download images directly to your mini-PC's hard drive

### Q18 - NINA on Mobile?
Nina is designed as a Windows application and works best on a desktop, laptop, or mini-PC. There are three ways to use it from your phone or tablet:

* **Touch 'N' Stars:** a free Nina plugin that gives Nina a touch-friendly web interface. Install the **Advanced API** and **Touch 'N' Stars** plugins from Nina's Plugins tab, then open `http://<mini-PC IP address>:5000` in your phone or tablet's browser. You may need to allow it through the Windows firewall. It covers the common tasks (equipment, framing, sequences and autofocus) but is a companion to Nina rather than a full replacement.
* **PI.N.S. (PI 'N' Stars):** a Linux version of Nina, based on Nina's code, designed to run on a Raspberry Pi and controlled through the Touch 'N' Stars interface. It's an option if you'd rather use a Raspberry Pi than a Windows mini-PC (see the [Raspberry Pi Setup Guide](install-pi.md) for running the Alpaca Driver on a Pi). It is a community project, not affiliated with the Nina authors, and hasn't yet been tested with the Alpaca Driver.
* **Remote desktop:** a remote desktop app lets you control the mini-PC itself over Wi-Fi or a mobile network. Keep in mind this might not provide the ideal user experience on a phone due to the smaller screen size and potential lag.

Links: [Touch 'N' Stars](https://github.com/Touch-N-Stars/Touch-N-Stars) · [PI.N.S.](https://github.com/MikeS11/pins)

### Q19 - Image Metadata?
Yes, Nina can do this! It has a handy plug-in called Session Manager that can record various metadata for each image, including:

* Coordinates (RA/Dec): So you know exactly where each image was pointing.
* Weather Conditions: Temperature, humidity, etc., which can be useful for analysis.
* Target Information: The object you were imaging.
* Star Detection Stats

This information is saved in CSV files, making it easy to import and use in other astrophotography software.


## Stellarium
### Q20 - Wi-Fi or Cable?
Stellarium doesn't require a USB connection to work with the Alpaca Driver. It can connect wirelessly through your Wi-Fi network. This means you can use Stellarium on various devices:

* Mini-PC: For a dedicated astrophotography setup.
* Laptop/Desktop: For planning and control from your primary computer.
* iPhone/Android Phone/iPad: For a portable planetarium and control interface.

### Q21 - Same Phone?
Yes, you can use Stellarium on the same phone where you have the Benro Polaris App installed. In the past, the BP App needed to run in the background. However, the Alpaca Driver can now keep the Polaris Wi-Fi connection alive even after you close the BP App. This is great for saving battery life on your phone.

