import { defineConfig } from 'astro/config';

// 部署到 GitHub Pages 时改这里：
// 用户主页仓库（flycat43.github.io）→ base 留 '/'
// 项目页仓库（personal-site 等）→ site 后面加仓库名，base 也写 '/仓库名'
export default defineConfig({
  site: 'https://flycat43.github.io',
  base: '/',
  output: 'static',
  build: { format: 'directory' },
});
