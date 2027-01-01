---
title: "How to Hear Aviation Weather on Shortwave: Shannon and New York VOLMET"
seoTitle: "Shannon and New York VOLMET Frequencies: Aviation Weather on HF"
description: "VOLMET stations read airport weather for pilots over the ocean, around the clock on shortwave. Frequencies for Shannon and New York, when to listen, and how."
kind: guide
app: globalsdr
published: 2027-01-12T12:00:00Z
hashtags: ["#VOLMET", "#AvGeek", "#ShortwaveRadio", "#Aviation", "#SWL", "#GlobalSDR"]
hero: /assets/posts/listen-to-aviation-weather-volmet-shortwave/hero.webp
heroAlt: "GlobalSDR scan groups including Aviation Volmet beside the live on-air schedule"
heroCaption: "Airport weather, read on the hour and half hour, for aircraft far from land."
readMinutes: 5
appPitch: "GlobalSDR connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers. Its built-in Aviation Volmet scan group steps through the VOLMET frequencies with signal hold, and the receiver map helps you pick one close to the North Atlantic. Free to download, no account. Not for navigation."
faq:
  - q: "What is VOLMET?"
    a: "A continuous broadcast of weather reports and forecasts for major airports, read out for aircraft in flight. On shortwave it serves aircraft over oceans and remote areas, beyond the reach of VHF radio."
  - q: "What mode is VOLMET in?"
    a: "Upper sideband (USB). Tune the listed frequency exactly in USB with a filter of about 2.7 kHz."
  - q: "Can I use VOLMET to plan a flight?"
    a: "No. Pilots use official briefings. Listening is a hobby, and the reports can be out of date by the time you hear them."
---

**Short answer:** VOLMET stations read the weather for major airports, in English, around the clock on shortwave in USB. Shannon VOLMET in Ireland uses 3413 kHz (at night), 5505, 8957 and 13264 kHz. New York VOLMET uses 3485, 6604, 10051 and 13270 kHz. Use the lower frequencies after dark and the higher ones in daylight, and tune a receiver near the North Atlantic.

## What VOLMET is

Over the oceans, aircraft are too far from land for normal VHF radio, so long-range HF radio carries the weather they need. VOLMET stations read out airport reports (METARs) and forecasts in a fixed order, on a fixed schedule, over and over. The voice is often synthetic now, calm and very regular, which is part of its odd charm.

## Frequencies

| Station | Frequencies (USB) | Notes |
| --- | --- | --- |
| Shannon VOLMET, Ireland | 3413 kHz (night), 5505, 8957, 13264 kHz | European and North Atlantic airports |
| New York VOLMET, USA | 3485, 6604, 10051, 13270 kHz | North American and Atlantic airports |

Shannon and New York take turns in a shared schedule across the hour. Other VOLMETs cover the Pacific, Asia and Australia; check a current frequency list before you rely on one.

## When and how to listen

1. **Pick the band for the time of day.** 5505 or 6604 kHz at night, 8957 or 10051 kHz around dusk and dawn, 13264 or 13270 kHz in daylight.
2. **Use a receiver near the path.** For Shannon, a receiver in Ireland, the UK or western Europe. For New York, one on the US east coast or in eastern Canada.
3. **Tune USB exactly on frequency**, with a filter around 2.7 kHz.
4. **Wait for the cycle.** Each station reads a set list; you may need a few minutes to hear a particular airport.

## The rules

Listening rules differ. In the US, listening to aviation broadcasts is generally legal. In the UK and some other countries, it is an offence to listen to transmissions not intended for general reception without authority, which can include aviation traffic. Check your country's rules first, and never use what you hear for real flight planning.

## Where I fit in

I build GlobalSDR at ORIENTPRO. It has an Aviation Volmet scan group that steps through these frequencies and holds on a signal when it finds one, so you can leave it running and let it find the open band. It is a listening hobby tool, not a flight briefing.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-scan.webp" alt="GlobalSDR scan groups with Aviation Volmet, 6 channels, among the built-in groups" loading="lazy" width="390" height="847"><figcaption>The Aviation Volmet scan group steps through the frequencies for you.</figcaption></figure>

Sources: [Irish Aviation Authority / AirNav Ireland](https://www.airnav.ie/) · [FAA Aeronautical Information Manual](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/) · [KiwiSDR public receivers](http://kiwisdr.com/public/)
