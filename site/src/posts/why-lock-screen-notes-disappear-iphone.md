---
title: "Why Lock Screen Notes Disappear on iPhone (and How to Keep One)"
seoTitle: "Why Lock Screen Notes Disappear on iPhone and How to Keep One"
description: "Lock screen note apps use Live Activities, which iOS ends after up to 8 hours and clears 4 hours later. Why notes vanish and how to keep one."
kind: guide
app: pinbord
published: 2026-12-08T02:06:00Z
hashtags: ["#iPhoneTips", "#LockScreen", "#iOS26", "#Productivity", "#ShoppingList", "#Pinbord"]
hero: /assets/posts/why-lock-screen-notes-disappear-iphone/hero.svg
heroAlt: "A sticky note on an iPhone Lock Screen fades away after hours pass, then comes back by itself"
heroCaption: "The note didn't break. iOS ended it on schedule."
readMinutes: 5
insightRows: [112, 113, 114]
appPitch: "Pinbord puts a note on your Lock Screen that you can tick off without unlocking, and brings it back by itself when iOS ends the card, from a widget tap, Control Center, the Action Button, Siri or a Shortcuts automation. It also offers a permanent Lock Screen widget and an optional wallpaper. No ads."
---

**Short answer:** nearly every "note on your Lock Screen" app shows the note as a Live Activity, the same feature as a delivery tracker or sports score. iOS lets a Live Activity run for up to 8 hours and then keeps it on the Lock Screen for up to 4 more before removing it, so about 12 hours at most. Nothing is broken when it vanishes. To keep a note in view all day, restart it automatically, or put it somewhere that doesn't expire: a Lock Screen widget or the wallpaper.

An Apple engineer laid out the limit on the developer forums: a Live Activity can be active for up to eight hours, and it stays on the Lock Screen up to four hours after it ends. Some lock screen note apps say this in their own descriptions ("iPhone clears Lock Screen notes after up to 12 hours").

## Your three options

| Option | Stays all day? | Interactive? | Good for |
| --- | --- | --- | --- |
| Live Activity (big card) | No, about 12 h max | Yes, buttons and checkboxes work | Today's list you tick off |
| Lock Screen widget | Yes | Small, mostly glance | A gate code, one line, a count |
| Wallpaper with the note on it | Yes | No | A sentence you want to see 100 times a day |

## Make a Live Activity come back by itself

If you like the big card, set it up to restart rather than fighting the limit:

1. Add a control for your note app to Control Center or the Action Button so one press brings it back.
2. In Shortcuts, create a Personal Automation (for example "When I unlock my iPhone in the morning" or at a time) that runs the app's "show note" action.
3. Turn off "Ask Before Running" so it happens quietly.

## Notes that vanish at random

If the card disappears long before 8 hours, check that Live Activities are allowed for the app (Settings, then the app, then Live Activities) and that you didn't swipe it away from the Lock Screen by accident. Developers report odd disappearances too, so a widget as a backup is worth it.

<figure class="op-shot"><img src="/assets/apps/pinbord/iphone-02.webp" alt="Pinbord shopping list note on the Lock Screen with Milk, Bread, Coffee beans and Eggs, some ticked, and a gate code" loading="lazy" width="390" height="845"><figcaption>Ticked off right on the Lock Screen.</figcaption></figure>

## Why I built Pinbord this way

I build Pinbord at ORIENTPRO, and the vanishing note was the reason. Pinbord uses all three places: the big interactive card, a permanent Lock Screen widget and an optional wallpaper. When the card expires, Pinbord brings it back from a widget tap, Control Center, the Action Button, Siri, or a Shortcuts automation it helps you set up, quietly, with no buzzing. You tick items off without unlocking, and there are no ads.

Sources: [Apple Developer Forums: maximum duration of a Live Activity](https://developer.apple.com/forums/thread/797676) · [Product Hunt: PinNote description](https://www.producthunt.com/p/pinnote-lock-screen-notes/pinnote) · [Apple Developer Forums: Live Activity disappearing](https://developer.apple.com/forums/thread/770130)
