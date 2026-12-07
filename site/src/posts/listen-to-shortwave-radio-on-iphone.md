---
title: "How to Listen to Shortwave Radio on iPhone Without a Radio"
seoTitle: "How to Listen to Shortwave Radio on iPhone (No Radio Needed)"
description: "You don't need a receiver or an antenna. Volunteers run over a thousand web SDRs you can tune from an iPhone. Here is how they work and how to use them well."
kind: guide
app: globalsdr
published: 2026-12-07T02:10:00Z
hashtags: ["#ShortwaveRadio", "#SWL", "#KiwiSDR", "#WebSDR", "#HamRadio", "#GlobalSDR"]
hero: /assets/posts/listen-to-shortwave-radio-on-iphone/hero.svg
heroAlt: "Dots for volunteer receivers light up around a world map while radio waves travel from one of them to an iPhone"
heroCaption: "The radio is somewhere else. Your phone just tunes it."
readMinutes: 6
insightRows: [70, 71, 72, 73]
appPitch: "GlobalSDR connects your iPhone or iPad to more than 1,300 volunteer KiwiSDR, OpenWebRX and WebSDR receivers. Type a frequency and it picks a free receiver that covers it, shows which station is scheduled right now (the schedule works offline), and draws the spectrum and waterfall natively. It opens one connection at a time and gives the slot back when you stop. Free, no account, no tracking."
---

**Short answer:** you can listen to shortwave on an iPhone today without buying anything. Volunteers around the world run software defined radio receivers (KiwiSDR, OpenWebRX and WebSDR) and let the public tune them over the internet. You pick a receiver near the signal you want to hear, tune it like a normal radio, and the audio streams to your phone.

I find this genuinely surprising every time I explain it to someone. A retired engineer in Montana has an antenna on his ranch, and you can sit on a train in Hanoi and turn his dial.

## Why your phone can't do it alone

An iPhone has no shortwave receiver inside. Shortwave sits between about 3 and 30 MHz, and catching it takes a long wire antenna and a radio built for those frequencies. Apps that promise "shortwave" without the internet are usually just playing internet radio streams of stations that also broadcast on shortwave. That is fine if you only want the BBC, but you never hear the band itself: the fading, the static, the station you didn't expect.

A web SDR gives you the real band. The receiver digitises everything from roughly 0 to 30 MHz, and each listener picks their own slice of it.

## The three networks

| Network | What it is | Things to know |
| --- | --- | --- |
| KiwiSDR | A small receiver board, thousands built, many shared publicly | Usually 4 to 8 listeners at once. Some owners set a time limit per session |
| OpenWebRX | Open source software that runs on many kinds of SDR | Often covers VHF and UHF too, depending on the owner's hardware |
| WebSDR | The original browser receiver, started at the University of Twente | Many listeners per receiver, but fewer of them, mostly in Europe |

Directories such as rx.kiwisdr.com and the WebSDR list at websdr.org show which receivers are up and how many slots are free.

<figure class="op-shot"><img src="/assets/apps/globalsdr/iphone-02.webp" alt="GlobalSDR server map with hundreds of volunteer receivers marked across the world" loading="lazy" width="390" height="844"><figcaption>Each dot is a receiver someone runs at home or at a club.</figcaption></figure>

## How to pick a receiver

1. **Pick one near the station, not near you.** To hear a Brazilian regional station on 60 m, choose a receiver in South America. Distance from the transmitter matters far more than distance from you.
2. **Check that it covers your frequency.** Most KiwiSDRs cover 0 to 30 MHz, but some owners limit it.
3. **Look for a free slot.** A full receiver will refuse you or kick you to a waiting state.
4. **Try a second one if it sounds bad.** Local noise varies wildly. A receiver in a quiet rural spot often beats one in a city, even if the city is closer.

## Etiquette, because these are people's own radios

The owner pays for the hardware, the electricity and the upload bandwidth. A few habits keep these receivers open to everyone:

- Close the tab or the app when you stop listening. An idle listener still uses a slot.
- Respect time limits. If the owner sets 60 minutes, don't reconnect over and over.
- Don't open the same receiver in several tabs.
- If you use one receiver a lot, look for its donation link or thank the owner on the network's forum.

## Tune by the clock, not only the dial

Shortwave broadcasters run on schedules, and many frequencies carry different stations at different hours. Schedules such as EiBi list who transmits where and when. Without one, you are often listening to a station without knowing what it is. Check the time in UTC, look up your frequency, and the signal suddenly has a name, a country and a language.

## How I do this on iPhone

I build GlobalSDR at ORIENTPRO, so this part is about my own app. It wraps the steps above into one screen: type a frequency, and it connects to a free receiver that covers it, shows what is scheduled there right now, and draws the waterfall so you can see signals before you hear them. It opens one connection at a time and releases the slot the moment you stop, which is the etiquette point above, built in.

<figure class="op-shot"><video autoplay muted loop playsinline preload="none" poster="/assets/apps/globalsdr/media/clip-2.webp" width="432" height="960" aria-label="GlobalSDR choosing a receiver from the list and map, then tuning a shortwave station"><source src="/assets/apps/globalsdr/media/clip-2.mp4" type="video/mp4"></video><figcaption>Picking a receiver and tuning in, recorded in the app.</figcaption></figure>

Browser tabs work too, and they cost nothing. If you only listen once a month, the KiwiSDR map in Safari is all you need.

Sources: [KiwiSDR public receiver list](http://rx.kiwisdr.com/) · [WebSDR.org](http://websdr.org/) · [OpenWebRX](https://www.openwebrx.de/) · [EiBi shortwave schedules](http://www.eibispace.de/)
