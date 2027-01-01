---
title: "Shortwave Time Signal Stations: WWV, WWVH, CHU and More"
seoTitle: "WWV Frequencies and Other Shortwave Time Stations (2027)"
description: "WWV, WWVH and CHU broadcast the exact time on shortwave around the clock. Their frequencies, how to tell them apart, and why listeners use them to test bands."
kind: guide
app: globalsdr
published: 2027-01-07T12:00:00Z
hashtags: ["#WWV", "#TimeSignal", "#ShortwaveRadio", "#Propagation", "#SWL", "#GlobalSDR"]
hero: /assets/posts/shortwave-time-signal-stations-wwv/hero.webp
heroAlt: "GlobalSDR memory channels with 15000 kHz WWV Fort Collins and 10000 kHz WWVH Hawaii, beside a logbook of catches"
heroCaption: "A time station is always there, which makes it the best test of whether a band is open."
readMinutes: 5
appPitch: "GlobalSDR connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers. It has a built-in Time Signals scan group, memory channels and a band conditions screen from live NOAA data, so you can check a path and know why it is open or closed. Free to download, no account."
faq:
  - q: "What frequencies does WWV use?"
    a: "WWV near Fort Collins, Colorado broadcasts on 2.5, 5, 10, 15, 20 and 25 MHz, 24 hours a day, in AM. WWVH in Hawaii uses 2.5, 5, 10 and 15 MHz."
  - q: "How do I tell WWV and WWVH apart?"
    a: "They share frequencies but WWV announces the time with a male voice and WWVH with a female voice, a few seconds apart. WWVH speaks first in each minute."
  - q: "Is the time from WWV accurate?"
    a: "The signal leaves the transmitter locked to the US national time standard. What you hear is late by the travel time of the signal, usually a few to tens of milliseconds over the air, plus any delay from an online receiver."
---

**Short answer:** WWV in Colorado broadcasts the exact time on 2.5, 5, 10, 15, 20 and 25 MHz around the clock. WWVH in Hawaii shares 2.5, 5, 10 and 15 MHz, and Canada's CHU uses 3330, 7850 and 14670 kHz. Shortwave listeners use them as beacons: if you can hear WWV on 15 MHz, the 15 MHz path from Colorado to you is open.

## The main stations

| Station | Where | Frequencies | How it sounds |
| --- | --- | --- | --- |
| WWV | Near Fort Collins, Colorado, USA | 2.5, 5, 10, 15, 20, 25 MHz | Ticks every second, a male voice gives UTC each minute |
| WWVH | Kauai, Hawaii, USA | 2.5, 5, 10, 15 MHz | Ticks, a female voice gives UTC each minute |
| CHU | Ottawa, Canada | 3330, 7850, 14670 kHz | Ticks, bilingual English and French voice |
| BPM | Shaanxi, China | 2.5, 5, 10, 15 MHz | Ticks and Chinese-language announcements |

WWV and WWVH are run by NIST, the US national standards lab, and CHU by the National Research Council Canada. Tune them in AM.

## How to tell WWV from WWVH

They share four frequencies, so on 5, 10 or 15 MHz you may hear both at once. Listen near the top of each minute: WWVH's female voice speaks first, then WWV's male voice a few seconds later. The ticks are slightly different too, which is why two stations can sound like a galloping horse.

## Why listeners use them

A time station never goes off the air and always sounds the same, so it is a perfect yardstick:

- **Is a band open?** Try WWV on 20 or 25 MHz in daytime. If it is loud, the high bands are working.
- **Which direction?** Hearing WWVH but not WWV tells you the path across the Pacific is better than the one across North America.
- **Is my antenna any good?** Compare WWV on 10 MHz from week to week at the same time.

WWV also carries short space weather alerts, and some minutes of each hour are set aside for tests and announcements.

## New Year's Eve and other moments

WWV is a favourite on New Year's Eve: UTC midnight falls at 7 pm in New York, midnight in London, 1 am in Berlin and 11 am on 1 January in Sydney. Tuning in for the beep is a small tradition for radio people.

## Tips

1. Start with 10 MHz: it works day and night on many paths.
2. In daylight, try 15, 20 and 25 MHz. At night, try 5 and 2.5 MHz.
3. From Europe, Africa or Asia, WWV is harder. Use a receiver in North America, or try BPM or CHU.
4. If the time sounds late, that is the travel time plus any internet delay.

## Where I fit in

I build GlobalSDR at ORIENTPRO. It has a Time Signals scan group with WWV, WWVH and others, and 15000 kHz WWV is the first memory channel in the demo for a reason. If a band sounds dead, I tune the nearest WWV frequency first before I blame the app or the receiver.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-memories.webp" alt="GlobalSDR memory channels: 15000 kHz WWV Fort Collins, 9395 WRMI, 7490 WBCQ, 8992 HF-GCS, 6604 New York Volmet, 10000 WWVH Hawaii" loading="lazy" width="390" height="847"><figcaption>Memory channels, with WWV and WWVH among them.</figcaption></figure>

Sources: [NIST: WWV](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv) · [NIST: WWVH](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwvh) · [NRC: CHU shortwave time](https://nrc.canada.ca/en/certifications-evaluations-standards/canadas-official-time/nrc-shortwave-station-broadcasts-chu)
