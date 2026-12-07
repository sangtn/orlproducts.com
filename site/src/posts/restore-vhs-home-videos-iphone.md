---
title: "How to Restore Old VHS Home Videos (and Finish on iPhone)"
seoTitle: "How to Restore Old VHS Home Videos: Capture, Then Restore on iPhone"
description: "Good VHS restoration starts with the tape and the capture, not AI. Identify your tape, capture it properly, then restore it on iPhone without uploading."
kind: guide
app: videoupscale
published: 2026-12-07T02:05:00Z
hashtags: ["#VHS", "#HomeVideos", "#DigitizeVHS", "#VideoRestoration", "#FamilyMemories", "#VideoUpscale"]
hero: /assets/posts/restore-vhs-home-videos-iphone/hero.svg
heroAlt: "A VHS tape feeding a capture cable into an iPhone that shows the same frame faded and restored side by side"
heroCaption: "Capture first, restore second. Most of the quality is decided before any app touches the file."
readMinutes: 7
insightRows: [38, 39, 40, 41, 42, 44, 45, 46, 47, 58, 59, 64, 68]
appPitch: "Video Upscale restores old footage on your iPhone or iPad: it fixes interlacing, dot crawl, faded and bleeding color, the torn band at the bottom of VHS frames, grain and shake, and keeps the sound as it was. It measures how much real detail a tape holds and tells you when 4K won't help. Nothing is uploaded. Clips up to 3 minutes at 1080p are free, with no watermark."
---

**Short answer:** restore a VHS home video in three steps. Capture the tape properly (a good VCR, an S-Video or composite capture device, full 720×480 interlaced). Keep that capture as your master. Then clean it up: deinterlace, fix color and noise, and scale to 1080p, which is about as far as VHS detail honestly goes. You can do the last step on an iPhone without uploading your family videos anywhere.

Every holiday someone gets handed a box of tapes. Here is how to do it once and do it right.

## Step 1: Work out what tape you have

| Tape | How to spot it | What plays it |
| --- | --- | --- |
| VHS | Full-size cassette, about 7.4 in wide | Any VHS VCR; an S-VHS deck is better |
| VHS-C | Small cassette from a camcorder | A VHS VCR with a VHS-C adapter, or the camcorder |
| S-VHS | Full size, marked S-VHS | An S-VHS deck |
| Video8 / Hi8 | Small tape, about the size of a cassette audio tape | An 8mm or Hi8 camcorder |
| MiniDV | Very small tape, marked DV | A DV camcorder or deck, with FireWire |

MiniDV is digital, so you copy the file over FireWire (tools such as DVRescue do this) rather than capturing an analog signal. Everything else in the table is analog and goes through the steps below.

## Step 2: Check the tapes before you play them

Old tapes can grow mold or shed oxide. Look through the window: white fuzz or spots on the tape are mold. Don't play a moldy tape in your only VCR. Send it to a cleaning service first. Fast-forward and rewind each good tape once before capturing, so it winds evenly.

If a tape is a one-off, like a wedding or a grandparent's voice, consider a professional transfer for that one. And whoever does it, don't make a DVD your only copy. Ask for a video file.

## Step 3: Capture properly

The capture decides most of the final quality. AI can't put back what a bad capture lost.

- Use the best player you can borrow. S-VHS decks with a built-in time base corrector (TBC) give steadier pictures, and they also play normal VHS.
- Use S-Video if the deck has it. It keeps brightness and color separate. Composite (the yellow plug) works but mixes them.
- Pick a capture device that records standard definition at 720×480 (NTSC) or 720×576 (PAL), interlaced. Avoid cheap "upscaling" dongles that deinterlace and sharpen while capturing; you can't undo that.
- Capture the whole tape in one go and keep that file as your master. Do every fix on a copy.

## Step 4: Restore the copy

Old video looks old for specific reasons, and each one has its own fix:

- Combing and jerky motion come from interlacing. Tape stores about 60 half-pictures a second (50 in PAL countries). Good deinterlacing, such as the QTGMC filter enthusiasts use on a computer, recovers smooth motion instead of throwing half of it away.
- Faded or bleeding color needs color correction, not just more saturation.
- Grain and color blotches are reduced separately, gently. Too much noise reduction makes faces look waxy.
- The torn band along the bottom of VHS frames is a tape-head artifact. It can be masked instead of cropping the picture.
- Shake from handheld camcorders can be smoothed, but keep pans as pans.

## Step 5: Pick an honest resolution

VHS holds roughly 240 to 330 lines of real detail. Scaling that to 1080p makes it look clean on a modern TV. Going to 4K mostly makes a bigger file with the same picture. If a tool promises 4K detail from VHS, it is inventing detail, and it often invents faces.

## Doing step 4 on an iPhone

If you would rather not learn AviSynth, Video Upscale does the restore step on an iPhone or iPad. Import your capture and it names what is wrong first (grain, color noise, interlacing), then fixes each problem. It measures how much real detail the tape carries and recommends a resolution, and the original file is never changed. It runs entirely on the device, which matters for family footage. Long tapes are fine: if the phone gets hot it pauses and picks up where it left off.

<figure class="op-shot"><img src="/assets/apps/videoupscale/iphone-04.webp" alt="Video Upscale listing what it found in a clip before restoring: grain and color blotches, and interlacing" loading="lazy" width="390" height="844"><figcaption>Video Upscale names what is wrong before it changes anything.</figcaption></figure>

<figure class="op-shot"><img src="/assets/apps/videoupscale/iphone-01.webp" alt="Video Upscale recommending 720p for a clip and marking 4K and 8K as not a better picture" loading="lazy" width="390" height="844"><figcaption>For this clip it recommends HD and says plainly that 4K and 8K would not look better.</figcaption></figure>

## What not to expect

No tool turns a 1990s camcorder tape into a modern 4K video. What you can get is the version that looks the way you remember it: steady, natural color, clear faces, sound intact. That is worth doing before the tapes get any older.

Sources: [VideoHelp forum: VHS capture guides](https://forum.videohelp.com/) · [AviSynth wiki: QTGMC](http://avisynth.nl/index.php/QTGMC) · [DVRescue (MiniDV transfer)](https://mipops.github.io/dvrescue/)
