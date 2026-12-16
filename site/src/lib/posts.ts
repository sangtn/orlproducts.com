// Guides (how-to answers) and Blog (stories and opinions) on orlproducts.com.
// Posts live at /guides/<id>.html and /blog/<id>.html; app pages list the posts that belong to them.
import { getCollection, type CollectionEntry } from 'astro:content';

export type Post = CollectionEntry<'posts'>;
export type Kind = 'guide' | 'blog';

export const SECTION: Record<Kind, { path: string; name: string; blurb: string }> = {
  guide: { path: 'guides', name: 'Guides', blurb: 'Step-by-step answers to the questions people ask about flying, exploring, old videos and the night sky.' },
  blog: { path: 'blog', name: 'Blog', blurb: 'Stories, opinions and lessons from building ORIENTPRO apps.' },
};

/** Posts that are out: not drafts, and published by now. `astro dev` also shows scheduled posts. */
export async function livePosts(): Promise<Post[]> {
  const now = Date.now();
  const all = await getCollection('posts', (p) => !p.data.draft && (import.meta.env.DEV || p.data.published.getTime() <= now));
  return all.sort((a, b) => b.data.published.getTime() - a.data.published.getTime());
}

export const postUrl = (p: Post) => `/${SECTION[p.data.kind].path}/${p.id}.html`;
export const postDate = (d: Date) => d.toLocaleDateString('en-US', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

/** Subjects that readers move between. Posts on a subject link to each other when their own app has few posts. */
const TOPICS: string[][] = [
  ['turbulenceforecast', 'aurora', 'babi', 'world-monitor', 'paddlepilot'],   // weather, sky and travel
  ['globalsdr', 'world-monitor', 'aurora', 'livemate'],                       // radio, space weather, news and streams
  ['videoupscale', 'videoeraser', 'livemate'],                                // video
  ['raykin', 'somavue'],                                                      // scans and anatomy
  ['vizmath', 'chemistry3d', 'somavue', 'omnidoc', 'origamilearn'],           // study
  ['speedgunner', 'pitchscore'],                                              // speed and sport
  ['pinbord', 'voiceclock', 'omnidoc'],                                       // everyday iPhone and notes
  ['mapzo', 'cardashboard', 'randonauting', 'paddlepilot'],                   // getting around
];

/** Up to `n` posts to read next: the same app first, then the same subject, then the rest. Each post starts at a
 *  different place in the list, so links spread over every post instead of piling up on the newest ones. */
export function relatedPosts(post: Post, all: Post[], n = 6): Post[] {
  const near = new Set(TOPICS.filter((t) => post.data.app && t.includes(post.data.app)).flat());
  const at = all.findIndex((p) => p.id === post.id);
  const ring = [...all.slice(at + 1), ...all.slice(0, Math.max(at, 0))];
  const rank = (p: Post) => (post.data.app && p.data.app === post.data.app ? 0 : p.data.app && near.has(p.data.app) ? 1 : 2);
  return ring.map((p, i) => ({ p, i, r: rank(p) })).sort((a, b) => a.r - b.r || a.i - b.i).slice(0, n).map((x) => x.p);
}
