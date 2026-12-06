# Release Notes

## Alpaca Benro Polaris Driver  

* **Version:** 3.0.0 Alpha 1
* **Release Date:** TBD
* **Availability:** Install by following the [Online Documentation](https://ogecko.github.io/alpaca-benro-polaris) Getting Started
* **License:** Distributed exclusively for backers of the [Kickstarter Project](https://www.kickstarter.com/projects/jdmorriso/alpaca-benro-polaris-driver-v20?ref=d1hx2v)
* **Current Branch:** dev3_0

## Demonstration Videos

* **Pilot Videos:** Sidbar Video menu links to [full YouTube channel](https://www.youtube.com/@jdm5001/featured), with v2.2 videos:
    * [40 - Deep Dive Podcast](https://youtu.be/ouJ52WcTY2M)
    * [41b - Installation on Win11](https://youtu.be/5nLtzFfNpXk)
    * [42 - Installation on Raspberry Pi](https://youtu.be/4_zNjTEfG6Y)
    * [43 - Beta Preview](https://youtu.be/YfUGk_6oSYE)
    * [44 - Galactic Panorama Workflow](https://youtu.be/f1YoKFxFse4)
    * [45 - Less Drift and Better Tracking](https://youtu.be/ugxQ13Z1Mu4)

## Win11 Upgrade Instructions

* If you are using ASCOM, upgrade to ASCOM Platform 7.1.3
* Remove the old `C:\Users\Nina\Documents\alpaca-benro-polaris>` directory.
* Follow the standard [Online Documentation](https://ogecko.github.io/alpaca-benro-polaris) Getting Started. The new `setup.bat` installs Git, uv, Python and every pre-requisite package for you, so there is no need to install or upgrade Python or pip yourself.
* WARNING: Update Stellarium Desktop Telescope Settings for Alpaca Driver V2.x
    * Recreate the Stellarium Desktop ASCOM Settings, as the Alpaca Driver name has changed in V2.x
    * Change the ASCOM Telescope Co-ordinate System to "Equinox of the date (JNow)", as this is the default for Alpaca Driver V2.x
    * Nina does not need to change, as it reads the correct settings from the Alpaca Driver

## What's new in v3.0 Alpha1

- **[SkySolver Link]**: The Pilot Sky Conditions page now links to [SkySolver](https://skysolver.app/solver). You can upload a sky image there to plate-solve it and get its stars, coordinates and field of view.

### NINA Features

### Stellarium Features


## Python Packages

- **[Python 3.13.15]**: Upgraded Python support from 3.13.9.
- **[Python 3.11]**: Minimum Python version supported.
- **[starlette 1.3.1]**: Upgraded aiohttp support from 0.49.1.
- **[aiohttp 3.14.3]**: Upgraded aiohttp support from 3.13.3.
- **[urlib3 2.7.0]**: Upgraded urlib3 support from 2.6.3.
- **[psutil 7.0.0]**: New dependency in Alpaca Driver v2.2.
- **[cryptography 48.0.1]**: New dependency in Alpaca Driver v2.2.
- **[requests 2.33.0]**: Made transitive dependency explicit in Alpaca Driver v2.2.
- **[idna 3.15]**: Made transitive dependency explicit in Alpaca Driver v2.2.
- **[numpy 2.3.5]**: Downgraded from 2.4.2. Note 2.4+ requires x86-64-v2, SIGILLs on pre-2009 CPUs. See issue #89.

## Documentation

- **[Documentation Site]**: The documentation is now a searchable website at [ogecko.github.io/alpaca-benro-polaris](https://ogecko.github.io/alpaca-benro-polaris/), with a version for each release. It is reorganised into Getting Started, Using the Driver, Reference and Help, with new guides for Deep-Sky, Planetary and Satellite Imaging and Preparing the MiniPC, new Architecture, Alpaca API and Catalog references, and troubleshooting split by topic
- **[CCDciel Guide]**: Add the CCDciel users guide for the Benro Polaris (use-ccdciel.md)
- **[Rotator Alignment]**: Add a section on the importance of Rotator Alignment, and how to perform a manual Position Angle Sync (ref-control.md)
- **[Kinematics Reference]**: Defines Reference Frames, Kinematic Flows and Correction Algorithms
- **[Microsoft Account]**: Prevent Windows from syncing Wi-Fi settings across PCs using the same Microsoft account (install-minipc.md)
- **[Auto Startup]**: Define how to make the Alpaca Driver start automatically on Windows (install-win.md, Step 5)
- **[Guiding 16-bit]**: Describe how to configure the guide camera as a 16-bit camera (guiding.md, Section 3.1)
- **[Guiding Calibration]**: Provide best practice recommendations in choosing a guiding calibration location (guiding.md, Section 4)
- **[Persit Alignment]**: Document the need to reset Multi-Point Alignment on new setup (ref-control.md, section Alignment III.F)
- **[Pano Orbitals]**: Descrone how to capture the moon or other orbitals in a workflow (use-pilot.md, Section 4.4)
- **[Troublshooting A6]**: How to troublshoot shortcut error messages on Windows
- **[Troublshooting B8]**: Single Star Alignment Will Not Complete
- **[Troublshooting C0]**: Improve communications reliability by reducing periodic network frequency scanning.
- **[Troublshooting C6]**: Added troubleshooting C6 for Win11 wifi diagnostic commands

## Bug Fixes

- **[Alt-Az Tracking Room]**: A goto to a sky target in alt-az mode now picks the M1/M3 turn that leaves at least 3 hours of tracking before a motor limit. Before, the shortest turn could stop just inside the limit, and an hour or two later an UNWIND would turn M1 a full circle in the middle of an exposure.

## Tested Compatibility
### Photography Equipment

* Benro Polaris Hw 1.4.1.4, Firmware V6.0.0.54, Astro V1.0.2.14 (JDM - Main Board replaced)
* Benro Polaris Hw 1.3.1.4, Firmware V6.0.0.54, Astro V1.0.2.14
* Benro Polaris Hw 1.3.1.4, Firmware V6.0.0.48, Astro V1.0.2.14
* Benro Polaris Hw 1.3.1.4, Firmware V6.0.0.40, Astro V1.0.2.11
* Benro Polaris Hw 1.2.1.2, Firmware V6.0.0.54, Astro V1.0.2.14 (VV)
* Canon R5, RF 16mm, EF 35mm MkII, RF 135mm, RF 100-500mm, RF 800mm.
* Canon R6 Mk II connected via USB3
* Canon R, 16mm 2.8, 24-240mm f4-6.3
* Canon 6D MkII, Canon EF 50mm f1.8
* Canon 800D, Sigma DC 17-50mm f2.8, Tamron 16-300mm f3.5-6.3
* Sony Alpha 7R IV
* Nikon Z8
* Pentax K1 150-450mm / Irix 45mm
* ZWO ASI585MC camera, a Sigma 120-400mm and 1.4x extender.
### Computing Equipment

* MacBook Pro with Apple M1 Pro CPU (Driver and CCDCiel)
* MacBook Pro 14” 2021 
* MacBook Pro 13” 2013
* Mele Quieter 4C, Intel N100 800Mhz (Driver and Nina)
* Minis Forum UM350 (Driver and Nina)
* ASUS Vivobook Pro 16X OLED K6604JV (Driver and Nina)
* Laptop Windows 10 Home (Driver and Nina)
* Desktop PC, AMD 7950X (Stellarium Desktop, Siril)
* Desktop PC, AMD Ryzen 5 3600
* Raspberry Pi Zero 2 W and up (Driver)
* GPS Receivers: u-blox 7 UBX-G7020; G71 G-Mouse VK-172; BN-808 G-Mouse UBX-M8030-KT; M10 G-Mouse UBX-M10050-KB (u-blox SR1612U10)
### Portable/Mobile Equipment

* iPhone 13 Max (Stellarium Mobile PLUS)
* iPad Pro 3rd Generation
* Samsung Galaxy S22 Ultra (Stellarium Mobile PLUS)
* Microsoft Surface Laptop 2
### Applications

* Sky Safari 7 Pro v7.3.6 iOS
* Benro Connect Android App v3.0.30, iOS App v1.5.0
* Benro Polaris Android App v3.0.27, iOS App v1.4.4
* Stellarium Mobile PLUS v1.12.9 Android and iOS.
* Stellarium Desktop v26.3 Qt6 Windows (recommended)
* Stellarium Desktop v26.2 Qt6 Windows 
* Stellarium Desktop v26.1 Qt6 Windows (DO NOT USE - unstable, prone to crash)
* Stellarium Desktop v25.2 Qt6 Windows (requires ASCOM Platform 7)
* Stellarium Desktop v24.3 Qt5 Windows (not Qt6 version)
* Stellarium Desktop v24.2 Windows
* Nina v3.2.0.9001, HocusFocus v4.0.0.1, LensAF v3.1.2.2, Scope Control  v2.0.2.1, Session Metadata 2.6.3.0
* Nina v3.2.0.9001, HocusFocus v3.0.0.21, LensAF v2.1.0.3, Scope Control  v2.0.2.1
* Nina v3.1.2.9001, HocusFocus v3.0.0.18, LensAF v2.1.0.2, Scope Control  v2.0.2.0
* Nina v3.1.1.9001, HocusFocus v3.0.0.17
* ASTAP 2026.05.19
* ASTAP 2026.02.09
* ASTAP 2024.08.11
* PHD2 v2.6.14
* CCDciel Version beta 0.9.87-3346 Windows
* GraXpert 3.1.0rc2
* Siril v1.4.5
* Siril v1.4.4
* Siril v1.4.3
* Siril v1.4.2
* Siril v1.4.0
* Siril v1.2.5
* Siril v1.2.3 de49749
### Drivers and Utilities

* Windows Remote Desktop v10.0.22621
* ASCOM Platform 7.1.3 (Build 4851)
* ASCOM Platform 7.1 (Build 4707)
* ASCOM Platform 7 Update 3 RC7 (not Update 2 version)
* ASCOM Platform 7 RC7
* ASCOM Platform 6.6 SP2
### Operating Systems

* Windows 11 Pro v24H2 
* Windows 11 Pro v23H2 
* Windows 10
* MacOS Sonoma 14.6.1
* MacOS Sequoia 15
* iOS 17.6  
* iPadOS v17.6.1
* Raspberry Pi OS (64-bit) Debian Trixie
* Raspberry Pi OS Lite (64-bit) Debian Trixie
### Browsers

* Firefox version 115+ 
* Google Chrome version 115+
* Microsoft Edge version 115+
* Apple Safari 14+

## Untested New Features
Please let us know if you can try any of these features.

- **[Lumix Nina Plugin]**: Supports Panasonic Lumix Cameras and Lens. Untested.
- **[Pentax on ASCOM]**: ASCOM Camera driver supports a range of cameras. Untested.

## Known Issues

- **[Python 3.14.0]**: Pyephem is does not have a compiled version for 3.14 as of end Nov 2025. Use Python 3.13.15 instead.

## Future Enhancements

- **[Software Delivery]**: Deliver as an App rather than a zip file, eliminating the command line.
- **[INDI support]**: Add support for INDI protocol, enabling apps like KStars.
- **[Emedded Driver]**: The driver should be embedded on the Benro Polaris Device. Benro Change.

## Deprecations

- **[RA 1.04]**: Special RA Axis move command in V1.0 has been replaced with Alpaca Pilot direct RA radial dial control.
- **[N-Point Alignment]**: N-Point Alignment in V1.0 has been replaced with Multi-Point Alignment
  