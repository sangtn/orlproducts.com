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
