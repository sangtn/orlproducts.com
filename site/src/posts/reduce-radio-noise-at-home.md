---
title: "Radio Full of Noise at Home? How to Find and Fix It"
seoTitle: "Shortwave Radio Noise at Home: Find and Fix the Source"
description: "Buzz and hiss on shortwave usually come from chargers, LED bulbs and routers in your own home. A three-step test to find the source and what actually fixes it."
kind: guide
app: globalsdr
published: 2027-01-10T12:00:00Z
hashtags: ["#ShortwaveRadio", "#RFI", "#SWL", "#HamRadio", "#RadioNoise", "#GlobalSDR"]
hero: /assets/posts/reduce-radio-noise-at-home/hero.webp
heroAlt: "Two GlobalSDR waterfalls: a busy amber waterfall on 5850 kHz and a blue one on 4840 kHz, both with clear station stripes"
heroCaption: "A quiet receiver shows clean stripes. A noisy home shows a fog across the whole band."
readMinutes: 6
appPitch: "When your own home is too noisy for shortwave, GlobalSDR connects your iPhone, iPad or Android phone to more than 1,300 volunteer KiwiSDR and OpenWebRX receivers, many of them in quiet rural places. It picks a free receiver that covers your frequency and shows the spectrum and waterfall so you can see the difference. Free to download, no account."
faq:
  - q: "Why does my shortwave radio only hear noise indoors?"
    a: "Homes are full of electronics that leak radio noise on the same frequencies: phone chargers, LED bulbs, routers, powerline network adapters, TVs and solar inverters. The noise is often stronger than distant stations."
  - q: "Does a longer antenna fix noise?"
    a: "Only if it is outside and away from the house. An antenna indoors picks up more of the same noise. Distance from the source matters more than length."
  - q: "What is a loop antenna and does it help?"
    a: "A small loop antenna is less sensitive to electrical noise close by and can be turned to null out a noise source. Many listeners in apartments find it the biggest single improvement."
---

**Short answer:** most shortwave noise at home is made at home. Run the radio on batteries, then switch off or unplug things one at a time (phone chargers first, then LED bulbs, then the router and any powerline adapters) while you listen to the noise. When it drops, you have found a source. The fixes are, in order: remove or replace the source, move the antenna outside and away from the house, use a small loop antenna, or listen through a receiver somewhere quieter.

## Why homes are so noisy

Almost every modern device runs on a switching power supply, a small circuit that chops current on and off thousands of times a second. Good ones are filtered. Cheap ones leak, and the leak lands across exactly the frequencies shortwave uses, 3 to 30 MHz. Power lines and house wiring then act as antennas and spread it around.

Common sources:

- **USB phone and laptop chargers,** especially cheap or unbranded ones
- **LED bulbs and dimmers**
- **Routers, modems and VDSL or fibre equipment**
- **Powerline network adapters** (networking over mains wiring), which can be among the worst
- **Plasma or older LCD TVs, set-top boxes and games consoles**
- **Solar inverters and battery chargers**

## The three-step test

1. **Take the radio off the mains.** Run it on batteries so the radio's own charger is not the problem.
2. **Turn things off one at a time** while you listen to a noisy part of the band. Leave each one off for a few seconds. Chargers and bulbs first, then the router, then the TV.
3. **Walk outside with a portable.** If the noise fades as you move away from the house, it is yours. If it is the same in the street, it may be a neighbour or a power line.

On a waterfall the noise is easy to see: a wide grey fog, or a comb of evenly spaced lines, that changes when you switch something off.

## What actually fixes it

- **Replace the worst offenders.** A well-filtered charger or a different brand of LED bulb can remove a whole band of noise.
- **Add ferrite chokes** to the cables of noisy devices, close to the device.
- **Move the antenna away from the house.** 10 m (about 30 ft) away is often worth more than doubling its length.
- **Use a small loop antenna.** It hears less of the electric noise nearby and can be turned to null one source.
- **Listen at a quieter time.** Some noise follows the household: chargers at night, office equipment by day.

If you live in a flat or a city centre, some noise cannot be fixed at your end, and that is not your fault.

## Where I fit in

I build GlobalSDR at ORIENTPRO, and noisy homes are a big reason it exists. It lets you listen through volunteer receivers, many of them on big antennas in the countryside, where the noise floor is far lower than in a flat. It is not the same as hearing it on your own antenna, and the volunteers who run those receivers deserve thanks. But it is a fair way to hear what the band really sounds like.

<figure class="op-shot"><img src="/assets/apps/globalsdr/media/screen-wwcr.webp" alt="GlobalSDR on 4840 kHz WWCR with a clean waterfall and S-meter" loading="lazy" width="390" height="847"><figcaption>A receiver in a quiet place: clear stripes, low noise floor.</figcaption></figure>

Sources: [ARRL: radio frequency interference](https://www.arrl.org/radio-frequency-interference-rfi) · [SWLing Post](https://swling.com/blog/) · [KiwiSDR public receivers](http://kiwisdr.com/public/)
