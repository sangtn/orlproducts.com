---
title: "How to Read an SDR Waterfall: AM, SSB, Morse and Digital"
seoTitle: "How to Read an SDR Waterfall: Signal Shapes Explained"
description: "Each signal type leaves its own shape on an SDR waterfall. How to spot AM broadcasts, single sideband voices, Morse, FT8 and noise, and pick the right mode."
kind: guide
app: globalsdr
published: 2027-01-04T12:00:00Z
hashtags: ["#SDR", "#Waterfall", "#ShortwaveRadio", "#HamRadio", "#SWL", "#GlobalSDR"]
hero: /assets/posts/how-to-read-an-sdr-waterfall/hero.webp
heroAlt: "Two SDR waterfalls in GlobalSDR: a blue waterfall on 4840 kHz and an amber waterfall on 5850 kHz with station labels"
heroCaption: "Same band, two colour schemes. The shapes are what matter."
readMinutes: 6
appPitch: "GlobalSDR draws a native spectrum and waterfall from more than 1,300 volunteer KiwiSDR and OpenWebRX receivers, with station names printed on the waterfall. Drag to tune, pinch to zoom, drag the passband edges, and switch between AM, SAM, LSB, USB, CW and NFM. Free to download, no account."
faq:
  - q: "Which way does time go on a waterfall?"
    a: "On most SDRs, new lines appear at the top and scroll down, so the top is now and lower lines are the past few seconds or minutes."
  - q: "How do I know if a signal is LSB or USB?"
    a: "Look at which side of the tuning line the signal sits on. Energy only above the line is upper sideband, only below is lower sideband. Amateur voice below 10 MHz is usually LSB and above 10 MHz usually USB."
  - q: "What are the thin stripes near 7074 and 14074 kHz?"
    a: "That is FT8, a digital mode used by ham radio operators. It looks like short rows of thin lines that start and stop every 15 seconds. You decode it with software, not by ear."
---

**Short answer:** on a waterfall, frequency runs left to right and time runs top to bottom. Brightness is strength. Then learn five shapes: a solid stripe with a centre line is AM, a stripe on one side of your tuning line is single sideband, a row of dots and dashes is Morse, neat rows of thin lines that start together are digital modes, and a wide smear with no edges is noise.

## The axes

- **Left to right:** frequency. Zoom in and one station fills the screen; zoom out and you see the whole band.
- **Top to bottom:** time. The newest line is at the top on most apps, and older lines scroll down.
- **Colour or brightness:** signal strength. Dark is quiet, bright is strong. Colour schemes differ, so read the shape, not the colour.

## Five shapes to learn

**1. AM broadcast.** A bright, steady stripe about 5 to 10 kHz wide, often with a sharp line in the middle. That line is the carrier. Music and speech fill the sides evenly. Tune the centre line and use AM (or SAM, which holds the carrier steady when the signal fades).

**2. Single sideband voice (LSB or USB).** A stripe about 2.5 to 3 kHz wide on only one side of where speech starts, with no carrier line. It comes and goes as people talk. If the voice sounds like a duck, you are on the wrong sideband or slightly off frequency. A rule of thumb for ham radio: below 10 MHz voices use LSB, above 10 MHz they use USB.

**3. Morse code (CW).** A very thin line that switches on and off: short and long marks in a column. Use CW mode with a narrow filter and tune until the tone is pleasant.

**4. Digital modes.** Thin, tidy lines in groups that all start and stop together. FT8 around 7074 kHz and 14074 kHz is the best known: rows of short lines every 15 seconds. You decode digital modes with software, not by ear.

**5. Noise.** A wide, fuzzy band with no clean edges, often with a regular comb of lines. Much of it comes from chargers, LED lamps and other electronics near the receiver. If the whole waterfall brightens at once, it is noise or a solar event, not a station.

## Fading and the time of day

Watch a distant AM station for a minute and you will see it brighten and fade. That is the path through the ionosphere changing. Whole bands also switch on and off with daylight: the low bands (below about 10 MHz) fill up after dark, and the high bands (15 to 22 MHz) are busiest in daylight. A quiet waterfall at noon on 6 MHz is normal.

## Practice in ten minutes

1. Tune 9.4 to 9.9 MHz in the evening where the receiver is. Count the AM stripes.
2. Move to 7.15 to 7.2 MHz and look for single sideband voices. Try LSB.
3. Jump to 7074 kHz and find the FT8 rows.
4. Finish on 10000 kHz: WWV or WWVH, a steady AM time signal, is a good test of the path.

## Where I fit in

I build GlobalSDR at ORIENTPRO. Its waterfall prints scheduled station names right on the stripes, so you can check your guesses against the broadcast schedule. It is still a forecast of what should be there, so the waterfall remains the truth.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-amber.webp" alt="GlobalSDR amber waterfall on 5850 kHz with schedule labels near 5850, 5857 and 5860 kHz" loading="lazy" width="390" height="847"><figcaption>Station labels on the waterfall come from the broadcast schedule.</figcaption></figure>

Sources: [Signal Identification Wiki](https://www.sigidwiki.com/) · [WSJT-X and FT8](https://wsjt.sourceforge.io/wsjtx.html) · [KiwiSDR public receivers](http://kiwisdr.com/public/)
