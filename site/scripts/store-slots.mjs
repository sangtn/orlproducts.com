// Store badges for the hand-written pages, filled in at build time from the app data.
//
// In a hand-written page, put a slot where a store badge belongs:
//   <store-slot data-app="puffly" data-store="appstore"><span>Coming soon to the App Store</span></store-slot>
//   <store-slot data-app="puffly" data-store="googleplay"></store-slot>
// data-app   the app's slug in site/src/data/apps.manual.json
// data-store appstore | googleplay
// optional   class="…" (moved onto the link), data-height="48" (badge height in px)
//
// Text that depends on whether the app is live yet:
//   <store-soon data-app="videoeraser" data-store="appstore">Coming soon to the App Store</store-soon>
//   <store-live data-app="videoeraser" data-store="appstore">On the <a href="{url}">App Store</a></store-live>
// store-soon keeps its content only while the app is not live there, store-live only once it is; {url} in a
// store-live becomes the store listing's URL. The tags themselves are always removed.
//
// JSON-LD: an object with "storeSlot": {"app": "videoeraser", "store": "appstore"} gets installUrl,
// downloadUrl and sameAs set to the listing once the app is live; "storeSlot" itself is always removed, so the
// structured data never names a store link before it works.
//
// When the app is live on that store (the last store sync found it), the slot becomes the official badge
// linking straight to the app's listing. Otherwise the slot's own content stays (a "coming soon" note, or
// nothing). Live means: appStore / googlePlay is set in site/src/data/apps/<slug>.json, which the sync
// only writes for apps the App Store API or the Google Play developer page returned.
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const BADGE_LANG = ['en', 'vi', 'ja', 'es', 'fr', 'de'];
const APPLE = { en: 'en-us', vi: 'vi-vn', ja: 'ja-jp', es: 'es-es', fr: 'fr-fr', de: 'de-de' };
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

export function loadApps(dataDir) {
  return Object.fromEntries(readdirSync(dataDir).filter((f) => f.endsWith('.json')).map((f) => {
    const a = JSON.parse(readFileSync(join(dataDir, f), 'utf8'));
    return [a.slug, a];
  }));
}

function badge(app, store, lang, cls, height) {
  const l = BADGE_LANG.includes(lang) ? lang : 'en';
  const name = esc(app.brand ?? app.name);
  const klass = cls ? ` class="${esc(cls)}"` : '';
  const link = 'target="_blank" rel="noopener" style="display:inline-flex;line-height:0;background:none;border:0;padding:0;box-shadow:none;height:auto"';
  if (store === 'appstore') {
    // Apple's black badge on light backgrounds, the white one in dark mode
    return `<a${klass} href="${esc(app.appStore.url)}" ${link} aria-label="Download ${name} on the App Store" data-store-badge="appstore">`
      + `<picture><source srcset="/assets/badges/app-store-white-${APPLE[l]}.svg" media="(prefers-color-scheme: dark)">`
      + `<img src="/assets/badges/app-store-black-${APPLE[l]}.svg" alt="Download on the App Store" width="${Math.round(height * 3)}" height="${height}" style="height:${height}px;width:auto;display:block"></picture></a>`;
  }
  return `<a${klass} href="${esc(app.googlePlay.url)}" ${link} aria-label="Get ${name} on Google Play" data-store-badge="googleplay">`
    + `<img src="/assets/badges/google-play-${l}.png" alt="Get it on Google Play" width="${Math.round(height * 3.36)}" height="${height}" style="height:${height}px;width:auto;display:block"></a>`;
}

const attr = (attrs, name) => attrs.match(new RegExp(`\\s${name}="([^"]*)"`))?.[1];

/** Returns { html, filled, kept, problems } for one page. */
export function fillStoreSlots(html, apps, lang = 'en') {
  let filled = 0, kept = 0;
  const problems = [];
  const out = html.replace(/<store-slot\b([^>]*)>([\s\S]*?)<\/store-slot>/g, (_, attrs, fallback) => {
    const slug = attr(attrs, 'data-app'), store = attr(attrs, 'data-store');
    const app = apps[slug];
    if (!app) { problems.push(`store-slot for unknown app "${slug}"`); return fallback; }
    if (store !== 'appstore' && store !== 'googleplay') { problems.push(`store-slot for ${slug}: data-store must be appstore or googleplay`); return fallback; }
    const live = store === 'appstore' ? app.appStore : app.googlePlay;
    if (!live) { kept++; return fallback; }
    filled++;
    return badge(app, store, lang, attr(attrs, 'class'), Number(attr(attrs, 'data-height')) || 48);
  });
  const isLive = (attrs, tag) => {
    const slug = attr(attrs, 'data-app'), store = attr(attrs, 'data-store');
    const app = apps[slug];
    if (!app || (store !== 'appstore' && store !== 'googleplay')) { problems.push(`${tag} with unknown app "${slug}" or store "${store}"`); return null; }
    return store === 'appstore' ? app.appStore : app.googlePlay;
  };
  const out2 = out
    .replace(/<store-soon\b([^>]*)>([\s\S]*?)<\/store-soon>/g, (_, attrs, inner) => (isLive(attrs, 'store-soon') ? '' : inner))
    .replace(/<store-live\b([^>]*)>([\s\S]*?)<\/store-live>/g, (_, attrs, inner) => {
      const live = isLive(attrs, 'store-live');
      return live ? inner.replaceAll('{url}', esc(live.url)) : '';
    })
    .replace(/(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>)/gi, (whole, open, json, close) => {
      if (!json.includes('"storeSlot"')) return whole;
      let data;
      try { data = JSON.parse(json); } catch { problems.push('invalid JSON-LD with storeSlot'); return whole; }
      const visit = (o) => {
        if (Array.isArray(o)) return o.forEach(visit);
        if (!o || typeof o !== 'object') return;
        if (o.storeSlot) {
          const { app: slug, store } = o.storeSlot;
          const app = apps[slug];
          const live = app && (store === 'appstore' ? app.appStore : store === 'googleplay' ? app.googlePlay : null);
          if (!app) problems.push(`JSON-LD storeSlot for unknown app "${slug}"`);
          delete o.storeSlot;
          if (live) {
            o.installUrl = live.url;
            o.downloadUrl = live.url;
            o.sameAs = [...new Set([...(Array.isArray(o.sameAs) ? o.sameAs : o.sameAs ? [o.sameAs] : []), live.url])];
          }
        }
        Object.values(o).forEach(visit);
      };
      visit(data);
      return `${open}\n${JSON.stringify(data, null, 1)}\n${close}`;
    });
  return { html: out2, filled, kept, problems };
}
