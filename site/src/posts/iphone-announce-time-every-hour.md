---
title: "How to Make Your iPhone Announce the Time Every Hour"
seoTitle: "How to Make Your iPhone Announce the Time Every Hour"
description: "iPhone has no built-in hourly chime, and many talking clocks stop after an iOS update. Your options, and what to check when announcements stop."
kind: guide
app: voiceclock
published: 2026-12-08T02:09:00Z
updated: 2026-12-16T02:00:00Z
hashtags: ["#iPhoneTips", "#Accessibility", "#VoiceOver", "#TimeManagement", "#TalkingClock", "#VoiceClock"]
hero: /assets/posts/iphone-announce-time-every-hour/hero.svg
heroAlt: "A clock face whose hand reaches the hour and a speech bubble says the time out loud"
heroCaption: "On the hour, out loud, even with the app closed."
readMinutes: 5
insightRows: [121, 122, 123]
appPitch: "Voice Clock says the time out loud on a schedule you choose, on the hour or every 30, 15, 10 or 5 minutes, with quiet hours and per-weekday rules. It's built on iOS 26's alarm system, so announcements survive a force-quit and a reboot, and if something stops working it tells you before you notice."
faq:
  - q: "Does the iPhone have an hourly chime?"
    a: "No. iOS has no setting that chimes or speaks on the hour. Apple Watch does have one: Settings, Accessibility, Chimes, on the watch. It taps or sounds each hour but doesn't say the time."
  - q: "Can Siri or Shortcuts tell me the time every hour?"
    a: "Siri answers when you ask. In the Shortcuts app you can make a Time of Day automation that speaks the time, but each automation covers one time of day, so a full day needs one for every hour you want."
  - q: "Why did my talking clock app stop announcing the time?"
    a: "Usually a permission was switched off, a Focus mode is silencing it, or an iOS update ended the background trick it relied on. Check permissions and Focus first, then open the app once so it can reschedule."
---

**Short answer:** iPhone itself doesn't chime or speak the hour. You have three routes: Apple Watch's Chimes (Settings, Accessibility, Chimes, on the watch), which taps or sounds every hour but doesn't speak; Siri ("Hey Siri, what time is it?") or VoiceOver, which tell you on demand; or a talking clock app that schedules announcements. With an app, the thing to look for is whether it keeps working after the app is closed, the phone restarts, or iOS updates, because that's where most of them fail.

## Why talking clocks keep breaking

Posts on AppleVis, the community for blind and low-vision Apple users, tell the same story every year or two: "My Chime app died", "stopped working after iOS 15", "none of them work on iOS 26". iOS limits what apps can do in the background, and older clocks relied on tricks that later versions of iOS closed. Even Apple Watch's chimes get reports of stopping at random.

## What to check when announcements stop

1. **Notifications or alarms permission** for the app is still on.
2. **Focus modes.** Sleep or Do Not Disturb can silence them. Allow the app, or set the app's own quiet hours instead.
3. **The ring/silent switch and volume.** Some apps follow the ringer, some use alarm volume.
4. **Low Power Mode** can delay background work for some apps.
5. **Open the app once** after an iOS update. Some need to reschedule.

## What a reliable talking clock should do

- Keep announcing after a force-quit and a reboot.
- Tell you when it can't, rather than going quiet.
- Let you choose intervals (hourly, half-hourly, every 15 minutes) and quiet hours.
- Work fully with VoiceOver. Many of the people who depend on a talking clock most are blind or have low vision.

<figure class="op-shot"><img src="/assets/apps/voiceclock/iphone-03.webp" alt="Voice Clock Schedules screen with Voice Clock is on and an every-day schedule active" loading="lazy" width="390" height="845"><figcaption>A schedule in Voice Clock: every day, every 15 minutes, with quiet hours.</figcaption></figure>

## Why I built Voice Clock on alarms

I build Voice Clock at ORIENTPRO. It's built on iOS 26's alarm system, which is why announcements keep going after a force-quit and a reboot, and it tells you if something goes wrong and why. You choose on the hour or every 30, 15, 10 or 5 minutes (custom intervals down to five seconds), active and quiet hours, per-weekday rules, and how it says the time, or write your own phrase. If you rely on VoiceOver and something in the app doesn't read well, I want to hear about it: info@orlproducts.com.

Sources: [AppleVis: accessible talking clock on iOS 26](https://applevis.com/comment/202781) · [AppleVis: replacement for the Chime app](https://www.applevis.com/forum/ios-ipados/replacement-chime-app) · [Apple Community: hourly chimes stop working randomly](https://discussions.apple.com/thread/253609852)
