// Guides and Blog posts (site/src/posts/*.md). Each post can belong to one app (its slug in data/apps).
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const posts = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/posts' }),
  schema: z.object({
    title: z.string(),
    seoTitle: z.string().max(70).optional(),
    description: z.string().min(70).max(160),
    kind: z.enum(['guide', 'blog']),
    app: z.string().optional(),
    published: z.coerce.date(),
    updated: z.coerce.date().optional(),
    hashtags: z.array(z.string()).default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),   // short Q&A shown at the end and as FAQPage data
    trend: z.string().optional(),                     // the seasonal or news hook this post answers (shown as a label)
    hero: z.string(),
    heroAlt: z.string(),
    heroPoster: z.string().optional(),   // still frame shown before a video hero plays
    ogImage: z.string().optional(),      // social preview image (raster); defaults to the app's first screenshot
    heroCaption: z.string().optional(),
    readMinutes: z.number(),
    appPitch: z.string().optional(),
    insightRows: z.array(z.number()).default([]),
    draft: z.boolean().default(false),
  }),
});

export const collections = { posts };
