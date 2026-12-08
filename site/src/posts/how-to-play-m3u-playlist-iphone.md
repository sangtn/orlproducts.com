---
title: "How to Play an M3U Playlist on iPhone and Apple TV"
seoTitle: "How to Play an M3U Playlist on iPhone and Apple TV"
description: "An M3U file is just a list of stream links. What M3U, M3U8, Xtream and EPG mean, how to load your provider's playlist on iPhone, and how to get it onto the TV."
kind: guide
app: livemate
published: 2026-12-08T02:02:00Z
hashtags: ["#M3U", "#IPTV", "#AppleTV", "#AirPlay", "#iPhoneTips", "#LiveMate"]
hero: /assets/posts/how-to-play-m3u-playlist-iphone/hero.svg
heroAlt: "A text file of stream links turns into a channel list on an iPhone and then plays on a TV over AirPlay"
heroCaption: "A playlist is a text file. The player turns it into channels."
readMinutes: 5
insightRows: [100, 101, 102]
appPitch: "LiveMate is a player for the playlists you already have: M3U and M3U8 links or files and Xtream logins, with favorites, categories, fast search and AirPlay to your TV. It comes with no channels, and it doesn't store or share your playlists or what you watch."
---

**Short answer:** an M3U (or M3U8) playlist is a plain text file that lists stream addresses, one per channel. iPhone and Apple TV have no built-in way to open one, so you need a player app. Get the playlist URL (or file) and, if your service offers it, an EPG guide URL from your provider, paste them into the player, and the channels appear. To watch on a TV, use the player's AirPlay button, or a player app on the Apple TV itself.

One thing first: a player only plays what you give it. Use playlists from a service you pay for, your own cameras or media server, or broadcasters that publish their own free streams. Many "free IPTV" lists online carry channels without permission, and I won't point you to any.

## What the words mean

| Term | What it is |
| --- | --- |
| M3U | A text playlist. Each channel is a name line (`#EXTINF`) and a stream address |
| M3U8 | The same format in UTF-8. Live streams themselves are often `.m3u8` (HLS) links |
| Xtream (Xtream Codes) | A login (server, username, password) that a player uses to fetch channels, films and the guide in one go |
| EPG | Electronic program guide: a separate XML link with what's on each channel and when |

## Loading a playlist on iPhone

1. Ask your provider for the M3U URL or the Xtream login. Copy it; don't type it.
2. Open your player and choose Add playlist. Paste the URL, or pick the .m3u file from the Files app.
3. If you have an EPG link, add it now so the guide fills in.
4. Wait for the channel list to load. Big lists can take a minute the first time.
5. Mark favorites so you're not scrolling through thousands of entries every evening.

If a playlist loads but channels won't play, the problem is almost always the stream, not the app: an expired subscription, a geo-blocked channel, or a link that changed.

## Getting it onto the TV

Apple TV doesn't open M3U files by itself either. Two routes:

- **AirPlay from the iPhone:** start the channel on your phone, tap the AirPlay icon and pick the Apple TV or AirPlay TV. Simple, but your phone stays busy.
- **A player on the Apple TV:** install a tvOS player and add the same playlist there. Better for long viewing.

<figure class="op-shot"><img src="/assets/apps/livemate/iphone-02.webp" alt="LiveMate Playlists screen with the Add Playlist panel open, offering M3U Playlist and Xtream Codes as the source type" loading="lazy" width="390" height="845"><figcaption>Adding a playlist: paste an M3U link or enter an Xtream login.</figcaption></figure>

## Where LiveMate fits

I build LiveMate at ORIENTPRO. It's a player for playlists you already have: M3U and M3U8 links or files, and Xtream logins, with favorites, categories, fast channel search and AirPlay to your TV. It ships with no channels, and it doesn't store or share your playlists or what you watch.

Sources: [Apple Community: playing an M3U playlist on Apple TV](https://discussions.apple.com/thread/256034205) · [VideoLAN forum: M3U playlists in VLC for iPhone](https://forum.videolan.org/viewtopic.php?p=501458) · [Apple Support: Use AirPlay to stream video](https://support.apple.com/en-us/102661)
