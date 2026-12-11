// Everything the homepage shows, derived from the app data (site/src/data/apps/*.json).
import { apps, pageUrl, shortName, isNew, type App } from './apps';
import { storeStats } from './stores';

export const site = (origin: string) => ({
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': 'Organization', '@id': `${origin}/#org`, name: 'ORIENTPRO',
      legalName: 'LA Investment and Trade Joint Stock Company', alternateName: 'ORIENTPRO – LA INVESTMENT & TRADE., JSC',
      url: `${origin}/`, logo: `${origin}/assets/images/favicon.png`, email: 'info@orlproducts.com',
      slogan: 'Small apps that tell you the truth.',
      sameAs: [
        'https://apps.apple.com/developer/orientpro-lam-an-investment-trade-jsc/id1614396757',
        'https://play.google.com/store/apps/developer?id=ORIENTPRO',
        'https://www.youtube.com/channel/UCfa6iYPp8crvKgW1KJ6OMzg',
        'https://www.threads.com/@orientpro_26',
        'https://www.instagram.com/orientpro_26/',
        'https://www.pinterest.com/orientproapps/',
        'https://www.facebook.com/profile.php?id=61595132532796',
      ],
    },
    { '@type': 'WebSite', '@id': `${origin}/#website`, url: `${origin}/`, name: 'ORIENTPRO', publisher: { '@id': `${origin}/#org` }, inLanguage: 'en' },
  ],
});

export const TELEGRAM = 'https://t.me/+MF4aYRoVeEJlMTVl';

const released = (a: App) => a.appStore?.released ?? '';
const updated = (a: App) => a.appStore?.updated ?? '';
const byBrand = (a: App, b: App) => shortName(a).localeCompare(shortName(b));
/** Newest releases first (the last 30 days), then A–Z by the name people know the app by. */
export const current = apps.filter((a) => a.group === 'current')
  .sort((a, b) => Number(isNew(b)) - Number(isNew(a)) || (isNew(a) && isNew(b) ? released(b).localeCompare(released(a)) : byBrand(a, b)));
export const legacy = apps.filter((a) => a.group === 'legacy').sort(byBrand);
/** New releases lead, then priority apps, then the most recently updated. */
export const featured = [...current].sort((a, b) => Number(isNew(b)) - Number(isNew(a)) || released(b).localeCompare(released(a)) * Number(isNew(a) && isNew(b))
  || Number(b.priority) - Number(a.priority) || updated(b).localeCompare(updated(a))).slice(0, 6);

export const stats = {
  total: apps.length,
  // live on each store, as the stores returned them on the last `npm run sync` (see lib/stores.ts)
  onAppStore: storeStats.appStore,
  onWatch: storeStats.watch,
  onPlay: storeStats.googlePlay,
  languages: new Set(apps.flatMap((a) => a.appStore?.languages ?? [])).size,
};

/** Clean in-app screens (no marketing caption) for device frames. Apps not listed have no clean screen yet. */
const CLEAN: Record<string, string> = {
  vizmath: '/assets/home/vizmath.webp',
  raykin: '/assets/home/raykin.webp',
  origamilearn: '/assets/home/origamilearn.webp',
  chemistry3d: '/assets/home/chemistry3d.webp',
  'world-monitor': '/assets/apps/world-monitor/iphone-02.webp',
  aurora: '/assets/apps/aurora/iphone-01.webp',
  pinbord: '/assets/apps/pinbord/iphone-03.webp',
  omnidoc: '/assets/apps/omnidoc/android-01.webp',
  globalsdr: '/assets/apps/globalsdr/media/clip-1.webp',
};
export const cleanShot = (a: App) => CLEAN[a.slug] ?? null;
/** The App Store / Play listing's first screenshot (usually a captioned poster); falls back to a clean screen. */
export const poster = (a: App) => a.screenshots.iphone?.[0] ?? a.screenshots.android?.[0] ?? CLEAN[a.slug] ?? null;
/** Device frame that matches where the screenshot came from. */
export const frameFor = (a: App) => (a.platforms.iphone ? 'iphone' : 'android');


/** Plain links to every app page and policy, kept for App Store and Play reviewers (and the 404 page's #app-directory link). */
export const directory = apps.map((a) => ({
  name: a.name,
  links: [
    ['Overview', a.generatePage ? pageUrl(a) : a.web.landing],
    ['Privacy', a.web.privacy],
    ['Terms', a.web.terms],
    ['Support', a.web.support],
  ].filter(([, h]) => h) as [string, string][],
})).filter((d) => d.links.length);


/** Launch spotlight under the hero. It disappears by itself after `until` (checked at build time), so set a new one per launch. */
export const spotlight = {
  slug: 'globalsdr',
  until: '2027-01-31',
  eyebrow: 'Just landed on Google Play',
  title: 'GlobalSDR is now on Android and Wear OS',
  text: 'Hear the world’s radio, live: 1,300+ real receivers on every continent, a live waterfall, what’s on air right now and NOAA band conditions. On iPhone, iPad, Apple Watch, and now Android phones, tablets and Wear OS watches.',
  image: '/assets/apps/globalsdr/media/hero-poster.webp',
  imageAlt: 'GlobalSDR on iPad, iPhone Duo and iPhone with live shortwave waterfalls',
};
export const showSpotlight = Date.now() < Date.parse(spotlight.until);

export { apps, pageUrl, shortName };
