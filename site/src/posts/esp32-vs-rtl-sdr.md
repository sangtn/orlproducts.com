---
title: "ESP32 vs RTL-SDR: Which Can Be a Radio, and What Can Each Hear?"
seoTitle: "ESP32 vs RTL-SDR: What Each Can Really Hear as a Radio"
description: "A US$7 ESP32 sees Wi-Fi and Bluetooth, a US$40 RTL-SDR hears FM, aircraft and more. What each can and can't receive, and what to pick for your first project."
kind: guide
app: globalsdr
published: 2027-01-14T12:00:00Z
trend: "Popular on our channel"
hashtags: ["#ESP32", "#RTLSDR", "#SDR", "#Maker", "#Arduino", "#GlobalSDR"]
hero: /assets/posts/esp32-vs-rtl-sdr/hero.webp
heroAlt: "GlobalSDR waterfall on 4840 kHz beside the receiver map of volunteer SDR receivers"
heroCaption: "Shortwave needs a receiver that reaches below 30 MHz. Neither a bare ESP32 nor a stock dongle is the easy way there."
readMinutes: 6
appPitch: "For shortwave from 0 to 30 MHz without building anything, GlobalSDR connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers, with a native spectrum and waterfall. It pairs well with an ESP32 or RTL-SDR project for the bands those cover. Free to download, no account."
faq:
  - q: "Can an ESP32 receive AM or FM radio?"
    a: "Not on its own. Its built-in radio only works in the 2.4 GHz band for Wi-Fi and Bluetooth. To hear AM or FM you add a receiver chip, such as an FM or AM/SW receiver module, and use the ESP32 to control it."
  - q: "Can an RTL-SDR hear shortwave?"
    a: "The stock tuner starts at about 24 MHz. Some dongles, such as the RTL-SDR Blog V3, add a direct sampling mode for HF, and others use an upconverter. Both need a long outdoor antenna to work well."
  - q: "Which should a beginner buy?"
    a: "For a radio project, an RTL-SDR dongle with its small antenna kit: you will hear FM, aircraft and weather radio on the first evening. For an electronics project, an ESP32: it is cheap and does Wi-Fi, sensors and displays."
---

**Short answer:** they are different tools. An ESP32 (about US$5 to $10) is a microcontroller whose only radio is a 2.4 GHz Wi-Fi and Bluetooth chip, so as a "radio" it can map Wi-Fi channels and signal strength, not play AM, FM or shortwave. An RTL-SDR dongle (about US$30 to $45) is a real wideband receiver from about 24 MHz to 1.7 GHz: FM broadcast, airband, aircraft positions on 1090 MHz, weather radio and more. For shortwave below 30 MHz, the RTL-SDR needs direct sampling or an upconverter and a long antenna.

## Side by side

| | ESP32 | RTL-SDR dongle |
| --- | --- | --- |
| Price | About US$5 to $10 | About US$30 to $45 |
| What it is | Microcontroller with Wi-Fi and Bluetooth | USB receiver that streams raw samples to a computer |
| Frequencies | 2.4 GHz band only | About 24 MHz to 1.7 GHz (HF with direct sampling or an upconverter) |
| Can hear FM, AM, shortwave | No, without an extra receiver chip | FM and VHF/UHF yes; shortwave with extra setup |
| Shows a waterfall | Of Wi-Fi channel activity, in hobby projects | Of any band it covers, with SDR software |
| Needs a computer | No | Yes, or a Raspberry Pi or phone |

## What an ESP32 can really do as a radio

- **A Wi-Fi channel view:** scan networks and show which channels are crowded and how strong each one is.
- **Bluetooth scanning:** list nearby Bluetooth devices and their signal strength.
- **Control a real receiver chip:** pair it with an FM or AM/shortwave receiver module, and the ESP32 becomes the tuner, display and web interface.
- **Stream audio from the internet:** internet radio, or a remote receiver you access online.

What it cannot do is receive AM, FM or shortwave with its own radio, whatever a video thumbnail says.

## What an RTL-SDR can do

- FM and DAB broadcast radio
- Aircraft voice on the airband (118 to 137 MHz) and aircraft positions on 1090 MHz (ADS-B)
- NOAA weather satellites and weather radio in some countries
- Ham radio on 2 m and 70 cm
- Shortwave, with the caveats above

Check your country's rules before listening to anything beyond broadcast and amateur bands.

## Which to pick

If you want to **hear things** on your first night, get the RTL-SDR with the small dipole kit. If you want to **build things**, get an ESP32, and add a receiver module later if radio catches your interest. If you want **shortwave** specifically, start with an online receiver and decide later whether to build one.

## Where I fit in

I build GlobalSDR at ORIENTPRO. It is not hardware: it connects to volunteer KiwiSDR and OpenWebRX receivers that cover 0 to 30 MHz on good antennas, which is the part that is hardest to do at home with a dongle or an ESP32. An RTL-SDR for aircraft and FM, plus an online receiver for shortwave, is a common and cheap combination.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-map.webp" alt="GlobalSDR receiver map with hundreds of volunteer receivers across North America and the North Atlantic" loading="lazy" width="390" height="847"><figcaption>Volunteer receivers on the map, each covering the whole shortwave range.</figcaption></figure>

Sources: [Espressif: ESP32](https://www.espressif.com/en/products/socs/esp32) · [RTL-SDR Blog V3 user guide](https://www.rtl-sdr.com/V3) · [KiwiSDR](http://kiwisdr.com/)
