---
title: "Are Radar Gun Apps Accurate for Pitch Speed?"
seoTitle: "Are Radar Gun Apps Accurate for Pitch Speed? What Phones Measure"
description: "Phones have no radar, so pitch speed apps use taps or video. Why tap timers miss by several mph, why video beats them, and why it still reads below a radar gun."
kind: guide
app: speedgunner
published: 2026-12-07T02:13:00Z
hashtags: ["#PitchSpeed", "#Baseball", "#Softball", "#PitchingVelocity", "#RadarGun", "#SpeedGunnerAI"]
hero: /assets/posts/are-radar-gun-apps-accurate/hero.svg
heroAlt: "A baseball travels from the pitcher to the plate while an iPhone marks the release and arrival frames and shows the pitch speed"
heroCaption: "A phone measures the whole trip. A radar gun catches the ball near the hand."
readMinutes: 6
insightRows: [80, 81]
appPitch: "SpeedGunner AI measures pitch, serve and ball speed from your iPhone camera. Sport mode keeps athlete profiles and season bests, and Lab mode lets you step through frames and export CSV. Each reading is built from two independent estimates and gets a Trust Grade from A to D with its error band. Five detailed measurements a day are free, and video never leaves your device."
---

**Short answer:** no phone app is a radar gun, because iPhones don't have radar. Apps measure pitch speed one of two ways. Tap timers, where you tap at release and again at the catch, are usually off by several mph because your thumb is slow and inconsistent. Video apps that time the ball frame by frame over a known distance are much better, often within 1 to 2 mph when set up well. Even then, expect the number to read a little lower than a radar gun, for a reason that has nothing to do with the app.

## Why tap timers miss

A 60 mph pitch from youth distance takes about half a second to arrive. Human reaction time varies by tens of milliseconds from tap to tap, and you are making two taps. If your timing is off by 0.05 seconds in total, that is about a 10 percent error, or 6 mph on that pitch. Some taps will be early, some late, and the average won't save you because you never know which one you got.

Tap timers are fine for a rough idea in the backyard. They are not fine for tracking whether a kid gained 2 mph over a winter.

## Why video does better

Video replaces your thumb with the camera clock. At 240 frames per second (slow motion on most iPhones), each frame is about 4 milliseconds, so you can place release and arrival very precisely. The rest comes down to setup:

- **Measure the distance.** Use the actual release point to the plate, not the rulebook distance. Pitchers release the ball several feet in front of the rubber, and that changes the answer.
- **Film from the side.** A camera behind the catcher can't see distance along the line of the pitch.
- **Use slow motion, in good light.** Low light means motion blur, and blur makes the release frame a guess.
- **Hold the phone still.** A tripod or a fence post beats a hand.

## Why video still reads lower than radar

A radar gun reports the fastest speed it sees, which is near the hand right after release. The ball then slows down on its way to the plate because of air drag, by several mph over a full pitch. A video timed from release to plate measures the average speed of the whole trip, so it lands below the radar's peak number. Neither is wrong. They are measuring different things.

So don't compare a video reading against a radar reading from a different day and conclude the kid lost speed. Compare video to video, measured the same way.

<figure class="op-shot"><img src="/assets/apps/speedgunner/iphone-02.webp" alt="SpeedGunner AI in Sport mode tracking a pitcher's throw with the estimated speed and a trust grade" loading="lazy" width="390" height="844"><figcaption>Sport mode, with the Trust Grade shown next to the number.</figcaption></figure>

## What a good app should tell you

The question to ask any speed app is not "is it accurate" but "does it tell me when it isn't". A useful reading comes with some idea of its error: how sure is it, what could have gone wrong (blur, a bad angle, a short distance). If an app shows every pitch as a confident decimal number with no error band, be suspicious.

## Full disclosure

I build SpeedGunner AI at ORIENTPRO, so I have an opinion here. I designed it around the points above: it calibrates from a distance you measure, builds each reading from two independent estimates, and gives a Trust Grade from A to D with its error band. When a clip is too blurry it says so. Lab mode lets you step through frames and export CSV if you want to check the math yourself. It is still an estimate from a camera, not a certified radar, and it doesn't pretend otherwise.

<figure class="op-shot"><img src="/assets/apps/speedgunner/iphone-06.webp" alt="SpeedGunner AI Lab mode frame scrubber showing time between marks, calibrated distance and the resulting speed" loading="lazy" width="390" height="844"><figcaption>Lab mode: time between two marks, the calibrated distance and the speed they give.</figcaption></figure>

Sources: [Alan Nathan, The Physics of Baseball](http://baseball.physics.illinois.edu/)
