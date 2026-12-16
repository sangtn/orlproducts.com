---
title: "What Is a KiwiSDR? How to Use One From Your Phone"
seoTitle: "What Is a KiwiSDR? How to Use a Public One From Your Phone"
description: "A KiwiSDR is a web-connected shortwave receiver its owner shares online. What it covers, how to find and tune one, and the etiquette that keeps them open."
kind: guide
app: globalsdr
published: 2026-12-13T12:00:00Z
trend: "Long winter nights on shortwave"
hashtags: ["#KiwiSDR", "#ShortwaveRadio", "#SDR", "#HamRadio", "#SWL", "#GlobalSDR"]
hero: /assets/posts/what-is-a-kiwisdr/hero.svg
heroAlt: "A small receiver board connected to a long wire antenna sends a waterfall of signals over the internet to a phone"
heroCaption: "Someone else's antenna, your ears."
readMinutes: 5
insightRows: [70, 71, 73, 75]
appPitch: "GlobalSDR connects your iPhone or iPad to more than 1,300 volunteer KiwiSDR, OpenWebRX and WebSDR receivers. Type a frequency and it picks a free receiver that covers it, shows which station is scheduled right now (the schedule works offline), and draws the spectrum and waterfall natively. It opens one connection at a time and gives the slot back when you stop. Free, no account, no tracking."
faq:
  - q: "What frequencies does a KiwiSDR cover?"
    a: "A KiwiSDR covers roughly 10 kHz to 30 MHz, which takes in longwave, medium wave (AM broadcast) and the whole shortwave range. What you can actually hear depends on the owner's antenna and local noise."
  - q: "How many people can use a KiwiSDR at once?"
    a: "Usually four to eight listeners, depending on the model and how the owner set it up. When it's full you'll be refused or queued, so try another receiver nearby."
  - q: "Do I need an account to use a public KiwiSDR?"
    a: "No. Public KiwiSDRs open in a web browser without an account. Some owners set a time limit per session or ask for a password at busy times."
---

**Short answer:** a KiwiSDR is a small software defined radio board that connects to an antenna and to the internet, so its owner can share it with the world. It covers roughly 10 kHz to 30 MHz (longwave, AM and all of shortwave), opens in an ordinary web browser, and usually takes four to eight listeners at a time. You pick one from the public map, tune it like a radio, and give the slot back when you're done.

## Where they come from

The KiwiSDR was designed as an open, low-cost board that plugs into a small single-board computer. Thousands were built, and many owners leave theirs public on the network at rx.kiwisdr.com. They sit on farms, rooftops, ships' masts and club stations, which is why a receiver far from cities often sounds cleaner than one close to you.

## How to use one in a browser

1. Open the public list or map and pick a receiver near the station you want to hear, not near you.
2. Check the frequency range and how many users are on it.
3. Type a frequency in kHz, choose AM for broadcasters or USB/LSB for hams, and adjust the passband.
4. Watch the waterfall. Signals show as bright traces, so you can see a station before you tune to it. If the waterfall is empty, check [which shortwave bands are open now](/guides/which-shortwave-bands-are-open-now.html).
5. Close the tab when you're finished.

## Etiquette

These are private radios shared for free. Respect time limits, use one tab per receiver, and don't leave one open in the background. Owners notice, and generous owners are why the network exists.

## KiwiSDR vs WebSDR vs OpenWebRX

| | KiwiSDR | WebSDR | OpenWebRX |
| --- | --- | --- | --- |
| What it is | Dedicated hardware board | Software, often university or club stations | Open-source software for many SDRs |
| Listeners | Usually 4–8 | Many at once | Depends on the host |
| Range | ~10 kHz–30 MHz | Depends on station | Often HF and VHF/UHF |

<figure class="op-shot"><img src="/assets/apps/globalsdr/iphone-02.webp" alt="GlobalSDR server map with hundreds of volunteer receivers around the world" loading="lazy" width="390" height="844"><figcaption>The receiver map in GlobalSDR: each dot is a volunteer's radio.</figcaption></figure>

## From your phone

Browsers work, but a phone screen is small for a waterfall and audio stops when you switch apps. I build GlobalSDR at ORIENTPRO to fix that on iPhone and iPad: type a frequency and it connects to a free receiver that covers it, shows what's scheduled there right now, draws the waterfall natively and keeps playing in the background. There's a longer walkthrough in [how to listen to shortwave radio on iPhone](/guides/listen-to-shortwave-radio-on-iphone.html). It opens one connection at a time and releases the slot when you stop.

Sources: [KiwiSDR public receiver list](http://rx.kiwisdr.com/) · [KiwiSDR project](http://kiwisdr.com/) · [rtl-sdr.com: Radio Silence, an iOS app for public KiwiSDRs](https://www.rtl-sdr.com/radio-silence-a-native-ios-app-for-listening-to-public-kiwisdrs)
