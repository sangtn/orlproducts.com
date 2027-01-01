---
title: "How to Listen to Ham Radio Without a License"
seoTitle: "How to Listen to Ham Radio Without a License: Bands and Modes"
description: "In most countries you need a licence to transmit on amateur radio, not to listen. Where ham voices are, which sideband to use, and the best times to tune."
kind: guide
app: globalsdr
published: 2027-01-08T12:00:00Z
hashtags: ["#HamRadio", "#AmateurRadio", "#SWL", "#ShortwaveRadio", "#SDR", "#GlobalSDR"]
hero: /assets/posts/listen-to-ham-radio-without-a-license/hero.webp
heroAlt: "GlobalSDR on 9395 kHz beside its band conditions screen showing good conditions on 80 to 40 metres at night"
heroCaption: "Ham bands follow the same day and night rhythm as every other part of shortwave."
readMinutes: 6
appPitch: "GlobalSDR connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers, with LSB, USB and CW modes, 10 Hz tuning steps in sideband, and a band conditions screen that says which ham bands are likely open at your location. It is receive-only. Free to download, no account."
faq:
  - q: "Do I need a license to listen to ham radio?"
    a: "In the US, Canada, the UK, Australia and most other countries, no: the licence is for transmitting. Check your own country's rules, especially for other kinds of radio traffic."
  - q: "Why do ham voices sound like Donald Duck?"
    a: "You are on the wrong sideband or slightly off frequency. Switch between LSB and USB, then tune in small steps until the voice sounds natural."
  - q: "What is the best ham band for beginners to listen to?"
    a: "40 m (7.0 to 7.3 MHz) in the evening and 20 m (14.0 to 14.35 MHz) in daytime. Both are busy almost every day."
---

**Short answer:** in most countries you need a licence to transmit on the amateur radio bands, not to listen. To hear ham voices, tune 7.125 to 7.3 MHz in LSB after dark, or 14.15 to 14.35 MHz in USB in daytime, and move slowly: each voice is only about 3 kHz wide.

## Is it legal?

In the US, Canada, the UK, Australia, New Zealand and most of Europe, anyone may listen to amateur radio. Hams talk in the open, and many expect listeners. The licence covers transmitting, because a transmitter can interfere with others.

Rules for other kinds of radio traffic vary more. In the UK, for example, listening to messages that are not meant for the general public, such as air traffic control, is not allowed without authority. Check your own country before you go beyond broadcast and amateur bands.

## Where the voices are

| Band | Frequencies (voice part) | Sideband | Best time |
| --- | --- | --- | --- |
| 80 m | 3.6 to 3.8 MHz (Europe), 3.6 to 4.0 MHz (Americas) | LSB | Night |
| 40 m | 7.05 to 7.2 MHz (Europe, Africa), 7.125 to 7.3 MHz (Americas), 7.05 to 7.3 MHz (Asia-Pacific) | LSB | Evening and night |
| 20 m | 14.15 to 14.35 MHz | USB | Daytime, long distance |
| 17 m | 18.11 to 18.168 MHz | USB | Daytime when solar flux is high |
| 10 m | 28.3 to 28.8 MHz | USB | Daytime around the solar maximum |

The rule of thumb: below 10 MHz, voices use LSB; above 10 MHz, USB. Band plans differ slightly between ITU regions, so the edges above are a guide.

## What you'll hear

- **Ragchews:** long, relaxed conversations, often between regulars on the same frequency every evening.
- **Contests:** weekends when the bands fill with fast, short exchanges of call signs and numbers. Great for hearing far-away stations.
- **Nets:** scheduled meetings with a controller, common on 80 m and 40 m.
- **DX:** contacts with distant or rare places, often with a pile-up of callers.
- **Digital modes and Morse:** FT8 on 7074 and 14074 kHz, Morse at the bottom of each band.

## How to tune single sideband

1. Pick LSB or USB for the band.
2. Set the filter to about 2.7 kHz.
3. Tune slowly in 10 Hz to 100 Hz steps. When the voice stops sounding like a duck and starts sounding human, stop.
4. On a waterfall, voices appear as a blocky stripe on one side of the tuning line.

## Where I fit in

I build GlobalSDR at ORIENTPRO. It connects to receivers that hams and listeners share, with LSB, USB and CW and fine tuning steps, and a band conditions screen that says which ham bands are likely open at night or by day for your location. GlobalSDR is receive-only. If listening makes you want to talk back, your national amateur radio society can tell you how to get licensed.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-bands.webp" alt="GlobalSDR band conditions: good on 80 to 40 m at night, Kp 3.3, solar flux 109, greyline in 6 hours" loading="lazy" width="390" height="847"><figcaption>Band by band, from live NOAA space-weather data.</figcaption></figure>

Sources: [ARRL band plan](https://www.arrl.org/band-plan) · [IARU Region 1 band plans](https://www.iaru-r1.org/on-the-air/band-plans/) · [Ofcom](https://www.ofcom.org.uk/)
