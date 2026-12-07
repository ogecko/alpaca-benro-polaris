---
title: ASCOM Alpaca driver for the Benro Polaris
---

# Alpaca Benro Polaris Driver

<p align="center">
  <img src="images/abp-hero.jpg" alt="The Alpaca logo and a Benro Polaris against the Carina Nebula" width="100%">
</p>

The Alpaca Benro Polaris Driver is an open-source [ASCOM Alpaca](https://ascom-standards.org/) driver for the [Benro Polaris Astro Edition](https://www.benro.com/en/product/benro-polaris.html). 

The driver leaves the Polaris firmware untouched, replacing the Benro app as the mount's controller. It implements its own pointing model, tracking, and guiding algorithms to dramatically improve accuracy, minimise drift, and unlock advanced astrophotography capabilities.

It integrates with popular astronomy applications, including [NINA](https://nighttime-imaging.eu/), [Stellarium](https://stellarium.org/en/), [PHD2](https://openphdguiding.org/), [CCDciel](https://www.ap-i.net/ccdciel/en/start), [SkySafari](https://skysafariastronomy.com/) and other ASCOM Alpaca applications. It also includes [Alpaca Pilot](./use-pilot.md), a browser app for controlling and monitoring the mount from a phone, tablet or PC.

The driver transforms the Polaris from a simple panorama platform into a capable astrophotography mount, supporting guided deep-sky exposures of up to 300 seconds and complex, multi-layered panoramas aligned to galactic, equatorial, or topocentric coordinate systems.


[Getting Started](./getting-started.md) · [Features](#features) · [Gallery](#gallery) · [Documentation](#documentation) · Video Playlists ([v2.2](https://www.youtube.com/playlist?list=PL5B1qfE_F9mFjg4Jb2zVQf3a41sgI5Ake), [v2.0](https://www.youtube.com/playlist?list=PL5B1qfE_F9mFwr-02vfALFQKvrGpzEA_D), [v1.0](https://www.youtube.com/playlist?list=PL5B1qfE_F9mEwhNBDOyi76xihVkCnHX-d))

</br>

## Features

The Alpaca Driver adds these capabilities to the Benro Polaris, beyond what the Benro app offers.

<table class="features">
  <tr>
    <td align="center" width="25%">
      <img src="images/icons/alignment.svg" width="64" alt=""><br>
      <b>Multi-Point Alignment</b><br>
      <sub>Auto-levels and corrects for polar, boresight and cone error</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/plate-solving.svg" width="64" alt=""><br>
      <b>Plate Solving</b><br>
      <sub>Solve and Sync on targets accurately and quickly with Nina or CCDceil</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/autofocus.svg" width="64" alt=""><br>
      <b>Autofocus</b><br>
      <sub>Hands-free focus runs with NINA and Hocus Focus, or CCDceil</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/sky-conditions.svg" width="64" alt=""><br>
      <b>Sky Conditions</b><br>
      <sub>Moon, cloud, jet stream, aurora and light pollution forecasts</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="25%">
      <img src="images/icons/stellarium.svg" width="64" alt=""><br>
      <b>Stellarium</b><br>
      <sub>Click a target in the planetarium and the Polaris slews to it</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/sync-guiding.svg" width="64" alt=""><br>
      <b>Sync Guiding</b><br>
      <sub>Guide by solve and syncing with your main camera, no guide scope needed</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/pulse-guiding.svg" width="64" alt=""><br>
      <b>Pulse Guiding</b><br>
      <sub>PHD2 guide-camera corrections for longer exposures</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/gps-receiver.svg" width="64" alt=""><br>
      <b>GPS Receiver</b><br>
      <sub>Plug in a USB GPS to set your site location automatically</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="25%">
      <img src="images/icons/catalog.svg" width="64" alt=""><br>
      <b>Deep Sky Catalog</b><br>
      <sub>500+ curated imaging targets, cross-referenced to 25+ catalogues</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/orbitals.svg" width="64" alt=""><br>
      <b>Orbital Tracking</b><br>
      <sub>Satellites, planets, moons, comets and meteor shower radiants</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/panoramas.svg" width="64" alt=""><br>
      <b>Panoramas</b><br>
      <sub>Plan and capture multi-pass astro landscapes, panoramas and mosaics.</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/astro-cameras.svg" width="64" alt=""><br>
      <b>Astro Cameras</b><br>
      <sub>Current Mirrorless, DSLR, and Astro cameras support with Nina or CCDCeil</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="25%">
      <img src="images/icons/pid-control.svg" width="64" alt=""><br>
      <b>PID Control</b><br>
      <sub>Closed-loop motor control on 3 axes for smooth, accurate tracking</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/pec.svg" width="64" alt=""><br>
      <b>Periodic Error Correction</b><br>
      <sub>Learns and cancels worm-gear error and residual drift</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/smart-gotos.svg" width="64" alt=""><br>
      <b>Smart Gotos</b><br>
      <sub>4 reference frames (Motor, Alt/Az, RA/Dec, Galactic), with planned flips, unwinds, backlash and interrupts</sub>
    </td>
    <td align="center" width="25%">
      <img src="images/icons/open-api.svg" width="64" alt=""><br>
      <b>Open Alpaca API</b><br>
      <sub>ASCOM Alpaca REST API with discovery, management, telescope, rotator and device actions</sub>
    </td>
  </tr>
</table>

</br>
</br>

## Gallery

These deep-sky images were captured with a Benro Polaris and the Alpaca Driver, using 200 mm to 400 mm camera lenses on a MiniCam8 (IMX585) astro camera, giving 680 mm to 2040 mm full-frame equivalent focal lengths, with sub-exposures from 2 s to 120 s. The Milky Way mosaic at the bottom is 48 panels (16 × 3), captured with the MiniCam8 and an EF 32 mm lens.

<p align="center">
  <img src="images/abp-gallery.jpg" alt="Gallery: Carina Nebula, Horsehead Nebula, Eagle Nebula, Lagoon Nebula, Cat's Paw Nebula, Tarantula Nebula, Centaurus A, Omega Centauri, Eastern Veil Nebula, and a Milky Way mosaic" width="100%">
</p>

## Compatible Software

<div class="compact" markdown>

| Application | What it does with the Polaris |
|---|---|
| [Stellarium Mobile PLUS](https://stellarium-labs.com/stellarium-mobile-plus/) | Slew from your phone or tablet |
| [Stellarium Desktop](https://stellarium.org/en/) | Point-and-click slewing, with the mount's live position on the sky |
| [SkySafari 7](https://skysafariastronomy.com/) | Mobile planetarium and slewing |
| [NINA](https://nighttime-imaging.eu/) | Imaging automation: sequencing, plate solving, framing, rotator and sync guiding |
| [CCDciel](https://www.ap-i.net/ccdciel/en/start) | Imaging, plate solving and guiding on Windows, macOS and Linux |
| [PHD2](https://openphdguiding.org/) | Pulse guiding with a guide camera |
| [ASTAP](https://www.hnsky.org/astap.htm) | Plate solving and stacking |
| [SharpCap](https://www.sharpcap.co.uk/) | Planetary video capture with astronomy cameras |
| [AutoStakkert!](https://www.autostakkert.com/) | Stacking the best frames of planetary videos |
| [Siril](https://siril.org/) | Stacking and processing, including panoramas |
| [Alpaca Pilot](./use-pilot.md) | Dashboard, catalog, alignment and diagnostics in any browser |

</div>

Other applications that support the ASCOM Alpaca standard should also work.

</br>

## Requirements

- **A Benro Polaris Astro Edition.** The driver is tested on hardware versions 1.2 to 1.4 with firmware V6.0.0.40 to V6.0.0.54. See the [Release Notes](./release-notes-v2.2.0.md#tested-compatibility) for the full list.
- **A camera and lens.** Any camera that NINA or CCDciel can control. Beta testers have used Canon, Sony, Nikon, Pentax and ZWO cameras with lenses up to 800 mm.
- **A computer to run the driver.** A Windows 11 laptop, a mini-PC mounted on the tripod, a Mac, or a Raspberry Pi (Zero 2 W and up). [Architecture](./ref-architecture.md#hardware-architectures) compares the options, and [Preparing the MiniPC](./install-minipc.md) sets up a fully self-contained MiniPC rig.

When you have these, follow the [Getting Started](./getting-started.md) guide.

</br>

## Documentation


<div class="compact" markdown>

| Guide | What's inside |
|---|---|
| **Getting Started** | |
| [Release Notes v2.2](./release-notes-v2.2.0.md) | New features, compatibility, fixes and known issues |
| [Video Playlists](https://www.youtube.com/playlist?list=PL5B1qfE_F9mFjg4Jb2zVQf3a41sgI5Ake) | Demos for [v2.2](https://www.youtube.com/playlist?list=PL5B1qfE_F9mFjg4Jb2zVQf3a41sgI5Ake), [v2.0/2.1](https://www.youtube.com/playlist?list=PL5B1qfE_F9mFwr-02vfALFQKvrGpzEA_D) and [v1.0](https://www.youtube.com/playlist?list=PL5B1qfE_F9mEwhNBDOyi76xihVkCnHX-d) (the basics) |
| [Installation](./getting-started.md#installing-the-driver) | [Quick-start](./getting-started.md#quick-start) steps, and guides for [MiniPC](./install-minipc.md), [Windows](./install-win.md), [macOS](./install-macos.md), [Pi](./install-pi.md) and [Docker](./install-docker.md) |
| [Initial Setup](./initial-setup.md) | Site location, alignment, and motor speed and worm gear calibration |
| **Using the Driver** | |
| [Alpaca Pilot](./use-pilot.md) | The driver's web app for controlling the Polaris from any browser |
| [Imaging](./img-dso.md) | [Deep-Sky](./img-dso.md), [Planetary](./img-planetary.md), [Satellite](./img-satellite.md) and [Panorama](./img-panoramas.md) workflows |
| [Applications](./use-nina.md) | Using [Stellarium](./use-stellarium.md), [NINA](./use-nina.md) and [CCDciel](./use-ccdciel.md) with the Polaris |
| [Guiding](./use-sync-guiding.md) | [Sync Guiding](./use-sync-guiding.md) with plate solves, or [Pulse Guiding](./use-pulse-guiding.md) with PHD2 |
| **Reference** | |
| [Architecture](./ref-architecture.md) | How the hardware and software fit together |
| [Control](./ref-control.md), [Kinematics](./ref-kinematics.md) | Alignment, tracking, PID, Kalman filter, mount geometry and corrections |
| [Config](./ref-config.md), [Catalog](./ref-catalog.md) | Every driver setting, and adding your own catalog entries |
| [APIs](./api-alpaca.md) | [Alpaca](./api-alpaca.md), [Telescope](./api-telescope.md), [Rotator](./api-rotator.md) and [Pilot](./api-pilot.md) references |
| **Help** | |
| [Troubleshooting](./help-troubleshooting.md) | [Install](./help-install.md), [Polaris](./help-polaris.md), [Network](./help-network.md), [NINA](./help-nina.md) and [Stellarium](./help-stellarium.md) problems |
| [FAQ](./help-faq.md) | Answers to common questions |

</div>

## Support the Project

The Alpaca Benro Polaris Driver is developed independently by David Morrison. If it has improved your nights under the stars, you can support continued development:

[![Buy Me a Coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=%E2%98%95&slug=DavidMorrison&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff)](https://buymeacoffee.com/DavidMorrison)

You can also back the [Kickstarter project](https://www.kickstarter.com/projects/jdmorriso/alpaca-benro-polaris-driver-v20?ref=7xf94o), which stays open to fund ongoing support and new features.

For questions, support, general help and to share your results, join the community on [Discord](https://discord.gg/GVTwNmpBpE).

## Use at Your Own Risk

This is not official Benro software. Benro may not support you, and using it may void your warranty. Extensive testing has kept the risk of hardware damage very low, but it is not zero.

- **Don't leave the mount unattended while the driver is controlling it.** If the driver loses its connection to the Polaris, the last movement command may continue indefinitely, and the driver cannot enforce its motor angle limits.
- **Only use the driver on an isolated, protected network.** The ASCOM Alpaca standard is open by design and is not secure.

## Acknowledgements

This project would not exist without the help of many people.

<details markdown="1">
<summary><b>Technical expertise, beta testers, backers and organisations</b></summary>

### Technical Expertise

* Vladimir Vyskocil - for his significant contribution to the project, the [Polaris protocol](https://github.com/vyskocil/Polaris/wiki/Polaris-protocol-commands), exploring an initial prototype, being a sounding board, and inspiration for this project.
* rbaranga - for contributing the GPS Receiver support
* Stefan Berg - for creating and maintaining N.i.n.a.
* Robert B. Denny - for his work in writing a template for Alpaca drivers everywhere.
* Steven Byrnes - and the SeeStar_alp driver developers for sharing their great work.
* Peter Simpson - for leading the ASCOM architecture and developing the conformance test suite.
* ASCOM Initiative Members - for their tireless standards work to improve astronomy device compatibility.

### Beta Testers
The beta testers' perseverance and feedback improved the documentation and the quality of the software.

* Vladimir Vyskocil
* bakermanz (Mark)
* LanzaSteve (Steve Everitt)
* Alex Murdock
* Daniel Michaud
* Paul C
* Spiderx01 (William Siers)
* 5x5Stuido (John Harrison)
* Ladislav (Ladi Slav)
* saltyminty (Mingyang Wang)
* hqureshi79 (Humayun Qureshi)
* Chris-F2024
* Cosimo (Cosimo Streppone)
* RjhNZ (Richard Healey)
* Matt17463 (Matthew McDaniel)
* Cynical Sarge (Andrew Sargent)

### Kickstarter Backers
Thank you to all the [Kickstarter project backers](https://www.kickstarter.com/projects/jdmorriso/alpaca-benro-polaris-driver-v20/community), especially those who pledged Game-Changing and That's-Awesome amounts. Let me know if you want to be anonymous.

### User Group Feedback
Thank you to everyone in the [Polaris Camera Controller Global Group](https://www.facebook.com/groups/326138891873755). More than 120 members supported the project in its first two days, and their requests set its priorities.

### Organisations and Services

* Benro - for creating and distributing such great products, including the Benro Polaris.
* Napkin AI - for making it so easy to create all the diagrams.
* Notebook LM - for the [Deep Dive Podcast](https://youtu.be/puRRH7VJ6cw) and helping synthesize the beta feedback.
* Grammarly - for reviewing and editing the documentation.
* GitHub - for hosting git and providing many vanilla dev support tools.
* Kickstarter - for helping so many creatives.

</details>
