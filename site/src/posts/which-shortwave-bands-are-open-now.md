---
title: "Which Shortwave Bands Are Open Right Now? How to Tell"
seoTitle: "Which Shortwave Bands Are Open Right Now? Day, Night and Greyline"
description: "Higher shortwave bands work by day, lower ones at night, and space weather shifts the line. How to read K index, solar flux and greyline before you tune."
kind: guide
app: globalsdr
published: 2026-12-07T02:11:00Z
hashtags: ["#ShortwaveRadio", "#Propagation", "#SWL", "#HamRadio", "#SpaceWeather", "#GlobalSDR"]
hero: /assets/posts/which-shortwave-bands-are-open-now/hero.svg
heroAlt: "The Earth turns slowly with a moving day and night line while band labels switch between open and closed"
heroCaption: "Most of band planning is knowing where the Sun is."
readMinutes: 6
insightRows: [72, 74, 75]
appPitch: "GlobalSDR has a band conditions dashboard built from live NOAA space weather data: K index, solar flux, sunspots, X-ray flares, a day and night outlook for each band and the time of your next greyline. The receiver map shows the day and night line, and the app picks a receiver that covers your frequency. Free, no account."
---

**Short answer:** a quick rule covers most nights. In daylight, listen on the higher bands (19 m, 16 m and 13 m, roughly 15 to 22 MHz). After dark, move down to 49 m, 41 m and 31 m (roughly 6 to 10 MHz). Then check two space weather numbers: a high K index (5 or more) means a geomagnetic storm, which can wipe out long paths, and a high solar flux means the higher bands open wider and stay open longer.

## Why the bands change during the day

Shortwave travels long distances by bouncing off the ionosphere, layers of charged gas 100 to 400 km up. Sunlight builds those layers up. More sunlight means the ionosphere can reflect higher frequencies, so the high bands open in daytime. At night the layers thin out, the high frequencies punch straight through into space, and the lower bands take over. The lower bands also carry farther at night because the absorbing D layer near the bottom fades away after sunset.

That is why broadcasters change frequency through the day. A station on 15 MHz at noon may be on 6 MHz at midnight.

## The common broadcast bands

| Band | Frequencies | When it works best |
| --- | --- | --- |
| 49 m | 5.90 to 6.20 MHz | Night, and the hours around dusk and dawn |
| 41 m | 7.20 to 7.45 MHz | Night and evening |
| 31 m | 9.40 to 9.90 MHz | Evening and night, some daytime |
| 25 m | 11.60 to 12.10 MHz | Day and evening |
| 19 m | 15.10 to 15.80 MHz | Daytime |
| 16 m | 17.48 to 17.90 MHz | Daytime, better when solar flux is high |
| 13 m | 21.45 to 21.85 MHz | Daytime, only when solar flux is high |

These are about the path, not about you. If you listen in daylight to a station where it is already night, the signal has to cross both, so pick a band that suits the middle of the path.

## Three space weather numbers worth checking

NOAA's Space Weather Prediction Center publishes all of these for free.

- **Solar flux (SFI).** A measure of solar radio output at 10.7 cm. Below about 80, the higher bands struggle. Above about 150, 16 m and 13 m can open across oceans.
- **K index.** Geomagnetic disturbance on a 0 to 9 scale. 0 to 2 is quiet. At 5 and above (a storm), signals on paths near the poles fade or vanish, and lower bands get noisy.
- **X-ray flares.** A strong flare can cause a sudden fade-out on the sunlit side of the Earth for minutes to an hour. If the whole band went silent at once in daytime, check for an M or X class flare.

## Greyline: the hour that surprises people

The greyline is the moving edge between day and night. Along that line the ionosphere is in an odd state: the absorbing layer has faded but the reflecting layers have not yet thinned. Low band signals can travel unusually far along it. If you are at sunrise and the station is at sunset, you can hear things that are impossible an hour later. Ham radio operators plan around this, and it works for broadcast listening too.

<figure class="op-shot"><img src="/assets/apps/globalsdr/iphone-03.webp" alt="GlobalSDR band picker showing broadcast and amateur bands with the most likely band highlighted" loading="lazy" width="390" height="844"><figcaption>The band picker jumps to the busiest scheduled frequency in each band.</figcaption></figure>

## Where I fit in

I build GlobalSDR at ORIENTPRO. The band conditions screen in the app pulls the same NOAA numbers described above and gives a day and night outlook per band, with the time of your next greyline. I still treat it as a forecast and not a promise. Propagation surprises everyone, which is part of the fun. If the dashboard says 13 m is closed, tune it anyway for a minute.

<figure class="op-shot"><video autoplay muted loop playsinline preload="none" poster="/assets/apps/globalsdr/media/clip-3.webp" width="432" height="960" aria-label="GlobalSDR band conditions dashboard with K index, solar flux and band outlooks"><source src="/assets/apps/globalsdr/media/clip-3.mp4" type="video/mp4"></video><figcaption>Band conditions from live NOAA data, recorded in the app.</figcaption></figure>

Sources: [NOAA SWPC space weather scales](https://www.spaceweather.gov/noaa-scales-explanation) · [NOAA SWPC: HF radio communications](https://www.spaceweather.gov/impacts/hf-radio-communications) · [EiBi shortwave schedules](http://www.eibispace.de/)
