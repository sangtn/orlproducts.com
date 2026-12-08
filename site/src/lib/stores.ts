// Live-on-store counts for /apps.html and the homepage. An app counts as live only when the store itself
// returned it on the last `npm run sync` (App Store: iTunes Lookup API; Google Play: the developer page).
// .github/workflows/store-sync.yml runs that sync every day and pushes any change, so new apps appear on their own.
import { apps, shortName, type App } from './apps';
import sync from '../data/store-sync.json';

export const APP_STORE_DEVELOPER = 'https://apps.apple.com/us/developer/orientpro-lam-an-investment-trade-jsc/id1614396757';
export const PLAY_DEVELOPER = 'https://play.google.com/store/apps/developer?id=ORIENTPRO';

const onPlay = new Set(sync.googlePlay ?? apps.flatMap((a) => (a.googlePlay ? [a.googlePlay.package] : [])));
export const liveOnAppStore = (a: App) => !!a.appStore;
export const liveOnPlay = (a: App) => !!a.googlePlay && onPlay.has(a.googlePlay.package);

/** Every app that is live on at least one store, A–Z by the name people know it by. */
export const storeApps = apps.filter((a) => liveOnAppStore(a) || liveOnPlay(a))
  .sort((a, b) => shortName(a).localeCompare(shortName(b)));

export const storeStats = {
  checked: sync.checked,
  appStore: apps.filter(liveOnAppStore).length,
  googlePlay: apps.filter(liveOnPlay).length,
  both: apps.filter((a) => liveOnAppStore(a) && liveOnPlay(a)).length,
  /** Distinct apps live anywhere: an app on both stores counts once. */
  live: storeApps.length,
  watch: apps.filter((a) => liveOnAppStore(a) && a.platforms.watch).length,
  wearOs: apps.filter((a) => liveOnPlay(a) && a.platforms.wearOs).length,
  inReview: apps.filter((a) => !liveOnAppStore(a) && a.iosStatus === 'in-review'),
  comingSoon: apps.filter((a) => !liveOnAppStore(a) && !liveOnPlay(a)),
};

/** "7 December 2026" */
export const checkedLabel = new Date(`${sync.checked}T00:00:00Z`).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
