---
title: "Why Old Home Videos Look Jerky or Stripy on a Modern Screen"
seoTitle: "Why Old Home Videos Look Jerky on a New TV: Interlacing Explained"
description: "Tape video is interlaced: 50 or 59.94 half-pictures a second. Shown wrong, it turns jerky or combed. How to check your file and fix it without losing motion."
kind: guide
app: videoupscale
published: 2027-01-13T12:00:00Z
trend: "Digitising holiday tapes"
hashtags: ["#VHS", "#HomeVideo", "#Deinterlacing", "#PAL", "#VideoRestoration", "#VideoUpscale"]
hero: /assets/posts/why-old-home-videos-look-jerky/hero.webp
heroAlt: "Three Video Upscale screens on iPhone: it says when 4K will not help, keeps everything on the device and keeps the original sound"
heroCaption: "Tape holds twice as many moments per second as most digital copies show."
readMinutes: 6
appPitch: "Video Upscale restores old footage on your iPhone or iPad: it fixes interlacing, dot crawl, faded and bleeding color, the torn band at the bottom of VHS frames, grain and shake, and keeps the sound as it was. It measures how much real detail a tape holds and tells you when 4K won't help. Nothing is uploaded. Clips up to 3 minutes at 1080p are free, with no watermark."
faq:
  - q: "Why does my digitised VHS have horizontal lines on moving things?"
    a: "That is combing. The video is interlaced, two half-pictures taken at different moments, and the player is showing both at once. Deinterlacing fixes it."
  - q: "Should old video be 25 fps or 50 fps?"
    a: "PAL tape carries 50 fields a second and NTSC about 59.94. Deinterlacing to 50 or 59.94 full frames a second keeps all the motion. Converting to 25 or 29.97 throws half of it away."
  - q: "Is PAL or NTSC my tape?"
    a: "Tapes from the UK, Ireland, most of Europe, Australia and New Zealand are usually PAL. Tapes from the US, Canada and Japan are usually NTSC. If in doubt, look at the label on the camcorder or the tape box."
---

**Short answer:** home video from tape is interlaced. Instead of full pictures, it stores half-pictures (fields) of alternating lines, 50 a second for PAL and about 59.94 for NTSC, each taken at a slightly different moment. A modern screen shows full frames, so a digital copy has to be deinterlaced. Done badly, you see stripes (combing) on anything that moves, or half the motion is thrown away and the video judders. Done well, each field becomes a full frame and the motion looks as smooth as it did on an old TV.

## What interlacing is

Old TVs drew the picture in two passes: first the odd lines, then the even lines, a fiftieth or sixtieth of a second apart. Camcorders recorded the same way. So one second of PAL tape holds 50 separate moments, and NTSC about 60, even though people often call it "25 fps" or "30 fps".

## The two ways it goes wrong

- **Combing.** The file keeps the two fields woven into one frame. On a still shot it looks fine. As soon as someone moves, you see saw-tooth stripes along every edge.
- **Judder.** The file throws one field away, or blends the two together, to make 25 or 30 full frames. The stripes are gone, but half the moments are too, so pans stutter and children running look jerky.

## How to check your copy

1. Find a shot with fast movement: a pan, a dog, a child on a swing.
2. Pause on it and zoom in. Stripes along edges mean the file is still interlaced.
3. Play it at full screen. If motion looks noticeably choppier than you remember from the TV, fields were probably dropped.
4. Check the frame rate in your player's info panel: 25 or 29.97 fps with no stripes usually means half the motion has gone.

## How to fix it

- **Keep the original capture.** If you captured the tape yourself, keep the interlaced file; you can always deinterlace again with a better tool.
- **Deinterlace to double rate:** 50 fps for PAL, 59.94 fps for NTSC. Each field becomes its own frame, so no moment is lost.
- **Use a motion-aware deinterlacer**, which rebuilds the missing lines from neighbouring fields rather than stretching one field.
- **Keep the shape.** A 4:3 tape should stay 4:3, not be stretched to fill a 16:9 screen.

If a copy was made at 25 or 30 fps with one field dropped, the missing moments cannot be brought back. Go back to the tape if you still have it.

## Where I fit in

I build Video Upscale at ORIENTPRO. It treats interlacing as the first job: it recovers the 50 or 59.94 moments a second that are on the tape rather than inventing new ones, then deals with dot crawl, faded colour and the torn band at the bottom of VHS frames. It also tells you honestly how much detail your tape holds, so you are not told 4K will help when it won't. Everything happens on your iPhone or iPad; nothing is uploaded.

Sources: [ITU-R BT.601 studio video standard](https://www.itu.int/rec/R-REC-BT.601/) · [FFmpeg yadif and bwdif filters](https://ffmpeg.org/ffmpeg-filters.html#bwdif)
