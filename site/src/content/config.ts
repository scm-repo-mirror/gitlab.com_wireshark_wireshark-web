import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/data/blog" }),
  schema: z.object({
    title: z.string(),
    author: z.union([z.string(), z.array(z.string())]),
    type: z.string(),
    categories: z.array(z.enum(['Announcement', 'Security', 'Tools'])),
    date: z.preprocess(
      (val) => {
        let date: Date | null = null;
        if (val instanceof Date) date = val;
        else if (typeof val === 'string') date = new Date(val);
        if (date && !isNaN(date.getTime())) {
          // Format as YYYY-MM-DD
          return date.toISOString().slice(0, 10);
        }
        return val;
      },
      z.string()
    ),
    featured_image: z.string().optional(),
    tags: z.array(z.string()).optional(),
    url: z.string(),
  })
});

export const collections = { blog }