---
title: "What Is SDR Radio? Software Defined Radio in Plain English"
seoTitle: "What Is SDR Radio? Software Defined Radio Explained Simply"
description: "An SDR turns radio signals into numbers and lets software do the tuning. What that means, what the waterfall shows, and three ways to try one for free."
kind: guide
app: globalsdr
published: 2027-01-03T12:00:00Z
trend: "New year, new hobby"
hashtags: ["#SDR", "#SoftwareDefinedRadio", "#ShortwaveRadio", "#RTLSDR", "#HamRadio", "#GlobalSDR"]
hero: /assets/posts/what-is-sdr-radio/hero.webp
heroAlt: "Two GlobalSDR screens with live spectrum and waterfall views, tuned to 9395 kHz and 4840 kHz"
heroCaption: "Every bright line on a waterfall is a signal. The software draws them; the antenna is somewhere else."
readMinutes: 6
appPitch: "GlobalSDR lets you use a real software defined radio before you buy one. It connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers, draws the spectrum and waterfall natively, and shows which station is scheduled on the frequency you tune. Free to download, no account."
faq:
  - q: "What does SDR stand for?"
    a: "Software defined radio. The hardware turns the radio signal into numbers, and software does the filtering, tuning and demodulation that knobs and circuits did in a classic radio."
  - q: "Do I need to buy hardware to try SDR?"
    a: "No. Thousands of SDR receivers are shared online through KiwiSDR, OpenWebRX and WebSDR. You can tune them in a browser or an app for free."
  - q: "What is the waterfall on an SDR?"
    a: "A picture of the band over time. Frequency runs left to right, time runs top to bottom, and brightness shows signal strength. Each bright vertical stripe is a station."
---

**Short answer:** a software defined radio (SDR) does in software what a classic radio does with circuits. A small piece of hardware turns a slice of the radio spectrum into numbers, and a computer or phone does the tuning, filtering and decoding. Because the software sees a whole slice at once, it can draw it as a live picture: the spectrum and the waterfall.

## Classic radio vs SDR

A classic radio picks one frequency with a tuned circuit, filters it, and turns it into sound. You hear one station at a time and you find the next one by ear.

An SDR works the other way round. The front end samples a wide piece of the spectrum, often several megahertz at once, and hands those samples to software. The software can then:

- show every signal in that slice as a picture,
- tune any of them by clicking or dragging,
- switch between AM, FM, single sideband (LSB, USB) and Morse (CW) without new hardware,
- change the filter width to cut out a neighbour.

The radio part has not gone away. It has just moved into code.

## What the spectrum and waterfall show

The **spectrum** is the line graph at the top: frequency left to right, signal strength up and down. Peaks are signals.

The **waterfall** is the same data over time. New lines appear at the top and scroll down, with brighter colours for stronger signals. A broadcast station is a steady bright stripe. A ham radio voice comes and goes. Morse looks like dashes. Once you have seen a few, you can read a band at a glance, which is the real reason people love SDR.

## What you need

| Way to try it | Cost | What you hear |
| --- | --- | --- |
| A shared online receiver (KiwiSDR, OpenWebRX, WebSDR) | Free | What reaches that receiver's antenna, anywhere in the world |
| A USB SDR dongle such as an RTL-SDR | About US$30 to $45 (about €30 to €45) | FM, aircraft, weather radio; shortwave needs extra work and a long antenna |
| A dedicated SDR receiver | US$100 and up | Full shortwave with better filters, still needs a good antenna |

Most beginners are surprised that the antenna matters more than the box. A US$40 dongle on a long wire in a quiet garden beats a US$400 receiver on a balcony next to a router.

## The easiest first step

Try a shared receiver before you buy anything. Volunteers run more than a thousand of them, many on big antennas in quiet places, and they are built for exactly this. Pick one in the country whose stations you want to hear, tune around after dark, and watch the waterfall fill up. If you still want your own hardware after a week, you will know which bands you care about.

## Where I fit in

I build GlobalSDR at ORIENTPRO. It is an app for those shared receivers: type a frequency and it connects to a free KiwiSDR or OpenWebRX receiver that covers it, draws the spectrum and waterfall, and tells you which station is scheduled there. It is receive-only and it will not replace your own antenna, but it is the quickest way I know to see what an SDR does.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-wrmi.webp" alt="GlobalSDR tuned to WRMI Radio Miami International on 9395 kHz AM, with a spectrum, a blue waterfall and mode keys" loading="lazy" width="390" height="847"><figcaption>Spectrum on top, waterfall below, and the mode keys you would find on a real receiver.</figcaption></figure>

Sources: [KiwiSDR public receivers](http://kiwisdr.com/public/) · [OpenWebRX](https://www.openwebrx.de/) · [WebSDR.org](http://websdr.org/) · [RTL-SDR quick start guide](https://www.rtl-sdr.com/rtl-sdr-quick-start-guide/)
