import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

// 构建时生成 /search-index.json，前端只拉这一个文件
export const GET: APIRoute = async () => {
  const posts = (await getCollection('posts', ({ data }) => !data.draft))
    .sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());

  const items = posts.map((p) => {
    const plain = (p.body ?? '')
      .replace(/```[\s\S]*?```/g, ' ')
      .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
      .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
      .replace(/[#>*_`~\-|]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();

    return {
      t: p.data.title,
      d: p.data.date.toISOString().slice(0, 10),
      g: p.data.tag,
      s: p.data.summary ?? '',
      b: plain.slice(0, 4000),
      u: `/articles/${p.id}/`,
    };
  });

  return new Response(JSON.stringify(items), {
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'public, max-age=600',
    },
  });
};
