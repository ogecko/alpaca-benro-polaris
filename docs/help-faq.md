# Frequently Asked Questions

## Alpaca Driver

### A1 - Is Alpaca a Device?
No. Alpaca is an astronomy standard, a kind of universal language that lets astronomy apps and devices communicate. The **Alpaca Driver** is a Python-based program that acts as a translator between your Benro Polaris and other Alpaca-compatible software.

### A2 - Runs on the Polaris?
Not currently. The Driver runs on a separate device, like a mini-PC, Laptop, MacBook, Raspberry Pi, or Desktop, that connects to the Polaris via Wi-Fi. This keeps the Polaris firmware untouched while allowing more powerful processing and flexibility.

### A3 - On a Phone or iPad?
Not directly. The Driver requires a Python runtime and continuous background processing, something mobile platforms like iOS and Android don’t reliably support due to battery-saving restrictions. Even the current Polaris app struggles with power drain during extended use.

However, you can still use your phone or tablet to **control** the system remotely:

- Use the **Alpaca Pilot App** via any modern browser (Chrome, Safari, Firefox, Edge) on mobile or tablet.
- Use **Stellarium PLUS** (iOS/Android) to control the Polaris via SynScan protocol.
- Use **Remote Desktop** apps to control your mini-PC from a phone or tablet and operate tools like NINA."

### A4 - On macOS?
Yes. The Alpaca Driver runs natively on macOS and is a fully supported platform. However, some companion applications have platform-specific limitations:

- NINA (for plate-solving, sequencing, autofocus) is Windows-only. A similar application called CCDciel can be used on macOS.
- Stellarium PLUS is available as a mobile app for iOS and Android

If you're using macOS, you can run the Driver directly and pair it with Stellarium Desktop or other Alpaca-compatible tools. 

### A5 - Why a PC or MiniPC?
The Alpaca Driver maintains real-time communication with the Polaris and exposes multiple control interfaces, including Alpaca, SynScan, HTTP, WebSockets, and Bluetooth. It also supports advanced features including plate-solving (via Nina/ASTAP), extended image sequencing (via Nina), QUEST modeling, Orbital tracking, PID-based motion control.  

These capabilities require:

- Persistent background processing without interruption 
- Concurrent handling of multiple communication stacks
- Real-time processing for time critical tasks
- Sufficient CPU and memory resources to support compute-intensive tasks
- Sufficient file storage for long imaging sessions

Mobile devices, while convenient, aren’t designed for this kind of sustained workload. A mini-PC offers the stability, performance, and flexibility needed.

### A6 - Better Mobile Support?
Possibly. There are promising directions:

- Embedding the Driver into Polaris firmware 
- Potentially exploring lightweight plate-solving on mobile devices

There is an open feature request to patch the Polaris firmware and embed the Driver directly into the device. While technically feasible, it’s a complex effort with firmware risks and IP concerns. It’s tracked as issue #33: Patch Polaris firmware to run Alpaca natively, but not planned for V2.0.

For now, the best experience comes from pairing the Polaris with a mini-PC and using mobile devices as remote interfaces.

### A7 - Usage Analytics?
From v2.2, Alpaca Pilot can send anonymous usage analytics (Google Analytics) to help plan improvements, such as which pages to develop further and which languages to translate into first. It is on by default, and you can turn it off at any time.

- **What is sent:** the name of each Pilot page you open (e.g. Dashboard or Catalog), the Pilot and Driver versions, and the general information every website visit sends, such as browser type, screen size and approximate country.
- **What is not sent:** your Driver's network address or hostname, your observing location, your equipment, your settings or your images. Pages are reported against a placeholder address rather than your own.
- **Offline:** nothing is sent when the browser has no internet connection, such as at a dark site.
- **To turn it off:** on the **Connect** page, open **Network Services**, turn off **Send Anonymous Usage Analytics** and select **Save**. Pilot stops sending straight away. You can also set `enable_analytics = false` in the [Configuration](./ref-config.md).

The online documentation also uses Google Analytics to count page views.

### A8 - Where to Get Help?
Join the Alpaca Benro Polaris community on [Discord](https://discord.gg/GVTwNmpBpE). It's the quickest place to ask questions, get help with setup and share your results.


## Benro Polaris

### B1 - Deep-Sky Imaging?
Yes, you can definitely use the Benro Polaris for deep-sky photography, but there are limitations! As an Alt/Az mount without auto-guiding, you're limited to relatively short exposures to avoid star trails. However, by combining a good camera, a longer lens (up to 800mm), and the advanced features unlocked by the Alpaca Driver and software like Nina, you can capture stunning images of deep-sky objects. 

Think of it this way: 

* Shorter Exposures are Key: Because the Benro Polaris isn't an equatorial mount, you need to keep your exposures short to prevent star trails.
* Stacking is Your Friend: To compensate for shorter exposures and capture fainter details, you'll use image stacking techniques. Nina can help you capture sequences of images that you'll combine later during processing.
* Software Enhances Hardware: The Alpaca Driver unlocks features like plate-solving and precise target centering, significantly improving your results.

### B2 - Longest Focal Length?
The maximum focal length you can effectively use with the Benro Polaris for astrophotography depends on factors like your camera, lens, the accuracy of your polar alignment, and even environmental conditions.

Here's some results from the Beta Testers:

* **800mm**: One user successfully captured deep-sky images using an 800mm lens and exposures of 20 seconds. Stacking around 180 images resulted in a high-quality, hour-long exposure. 
* **2720mm**: Another user, pushed the limits further, achieving impressive results at an equivalent focal length of 2720mm by combining an EF 400mm lens, a 2x extender, a MiniCAM8 IMX 585 camera and a guide camera, taking 120s images of NGC 1970 The Thorny Blue Rose Nebula. This demonstrates the Benro Polaris's potential for longer focal lengths with the right equipment and settings. 
  
Keep in mind that longer focal lengths amplify any tracking errors, making precise polar alignment and potentially shorter exposures crucial.

### B3 - Better Aiming?
Yes, the Benro Polaris often exhibits consistent aiming inaccuracies, especially after re-engaging sidereal tracking post-slewing. The Alpaca Driver V2.2 dramatically enhances mount accuracy, stability and responsiveness. The new PID Motion control eliminates backlash compensation, improves aiming accuracy, manages acceleration profiles, and support real-time redirection.

### B4 - Better Tracking?
Yes, significantly. Alpaca V2.2 introduces major improvements to tracking precision and capabilities. Key improvements include

- **PID Motion Control:** The Driver features a real-time PID-based motion controller that replaces the native Polaris firmware, delivering smoother tracking, faster recovery from disturbances.
- **Plate-Solving:** By integrating with tools like ASTAP and NINA, the Driver enables precise target acquisition and automatic centering, correcting for mount misalignment.
- **Multi-Point Alignment:** The Driver supports QUEST modeling, allowing users to build a multi-point sky model that compensates for polar misalignment, cone error, and mount flexure.
- **Pulse-Guiding:** ASCOM Alpaca pulse-guiding support enables real-time corrections from guiding software like PHD2, improving long-exposure tracking accuracy and eliminating drift.
- **Periodic Error Correction:** Designed specifically for the Benro Polaris's three independant motors.
- **Orbital Tracking:** The Driver can track over 32,000 satellites, planets, and moons using real-time TLE data, updating mount setpoints every 200 ms for accurate tracking of fast-moving or dynamic targets.

### B5 - Heaviest Load?
The Benro USA website claims that the Astro version of the Polaris can support a **payload of 7 kg** (15.4 lb). An impressive capacity for such a compact mount, especially without a counterweight. Benro’s Polaris marketing brochure also specifies a torsional capacity of 70 kgf·cm. This is a measure of torque, equivalent to the following loads at different distances from the axis of rotation:

- **70 kgf at 1 cm**
- **7 kgf at 10 cm**
- **1.75 kgf at 40 cm**

These figures illustrate how the same torque can be produced by different loads acting at different distances.

I have tested the performance of the Polaris with my rig up to around 4.4kg (Canon R5, RF 800mm lens, Dew Heater, Mini-PC, Gemini Focuser, ArcaSwiss Mounting Bar, Svbony 50mm Guide Scope, Touptek GPM462M Guide Camera). The Polaris seems to easily handle this load and performs sidereal tracking well. 

## NINA
### N1 - Sharing Camera USB?
You don't need to connect your camera to both Nina and the Benro Polaris App simultaneously. Choose one or the other. Once you've set up your mount, Nina can handle all imaging functions, including:

* Autofocus
* Plate Solving
* Framing
* Image Sequencing

After capturing your images in Nina, you can always disconnect your camera and go back to using the BP App if needed.

### N2 - Camera to Polaris?
When using Nina or CCDciel for imaging, you don't need to keep your camera plugged into the Benro Polaris. Once the mount is set up, connect your camera directly to the mini-PC running Nina via USB.

Nina takes over. Focusing: Using your camera's lens autofocus motor or an external focuser. Plate Solving: To confirm and correct the Benro Polaris's pointing. Image Capture: Taking sequences of light, dark, bias, and flat frames.

### N3 - Camera SD Card?
No, Nina doesn't directly access the images stored on your camera's SD card. Instead, it communicates directly with the camera through the USB cable using either a native camera driver (for supported Canon and Nikon cameras) or an ASCOM camera driver (for Sony and other camera models). 

This direct communication allows Nina to 

* Control camera settings
* Capture images
* Download images directly to your mini-PC's hard drive

### N4 - NINA on Mobile?
Nina is designed as a Windows application and works best on a desktop, laptop, or mini-PC. There are three ways to use it from your phone or tablet:

* **Touch 'N' Stars:** a free Nina plugin that gives Nina a touch-friendly web interface. Install the **Advanced API** and **Touch 'N' Stars** plugins from Nina's Plugins tab, then open `http://<mini-PC IP address>:5000` in your phone or tablet's browser. You may need to allow it through the Windows firewall. It covers the common tasks (equipment, framing, sequences and autofocus) but is a companion to Nina rather than a full replacement.
* **PI.N.S. (PI 'N' Stars):** a Linux version of Nina, based on Nina's code, designed to run on a Raspberry Pi and controlled through the Touch 'N' Stars interface. It's an option if you'd rather use a Raspberry Pi than a Windows mini-PC (see the [Raspberry Pi Setup Guide](install-pi.md) for running the Alpaca Driver on a Pi). It is a community project, not affiliated with the Nina authors, and hasn't yet been tested with the Alpaca Driver.
* **Remote desktop:** a remote desktop app lets you control the mini-PC itself over Wi-Fi or a mobile network. Keep in mind this might not provide the ideal user experience on a phone due to the smaller screen size and potential lag.

Links: [Touch 'N' Stars](https://github.com/Touch-N-Stars/Touch-N-Stars) · [PI.N.S.](https://github.com/MikeS11/pins)

### N5 - Image Metadata?
Yes, Nina can do this! It has a handy plug-in called Session Manager that can record various metadata for each image, including:

* Coordinates (RA/Dec): So you know exactly where each image was pointing.
* Weather Conditions: Temperature, humidity, etc., which can be useful for analysis.
* Target Information: The object you were imaging.
* Star Detection Stats

This information is saved in CSV files, making it easy to import and use in other astrophotography software.


## Stellarium
### S1 - Wi-Fi or Cable?
Stellarium doesn't require a USB connection to work with the Alpaca Driver. It can connect wirelessly through your Wi-Fi network. This means you can use Stellarium on various devices:

* Mini-PC: For a dedicated astrophotography setup.
* Laptop/Desktop: For planning and control from your primary computer.
* iPhone/Android Phone/iPad: For a portable planetarium and control interface.

### S2 - Same Phone?
Yes, you can use Stellarium on the same phone where you have the Benro Polaris App installed. In the past, the BP App needed to run in the background. However, the Alpaca Driver can now keep the Polaris Wi-Fi connection alive even after you close the BP App. This is great for saving battery life on your phone.

