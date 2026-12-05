import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// 文章：在 src/content/posts/ 下放 .md 文件，文件名就是网址
// 例：2026-12-05-hello.md → /articles/2026-12-05-hello
const posts = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/posts' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    tag: z.string().default('随笔'),
    summary: z.string().optional(),
    /** 设为 true 就不出现在列表里，方便写一半先存着 */
    draft: z.boolean().default(false),
  }),
});

export const collections = { posts };
