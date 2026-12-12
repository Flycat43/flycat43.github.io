# 个人网站 · STATUS

## 目标
三合一个人站：文章 / 视频 / 插件下载 / 美学 / 具身智能，首页先立「人」。
公网访问（GitHub Pages），Astro 静态站，Markdown 写文章。

## 首页视觉迭代（2026-12-12）
- 已测旧版：短屏首屏放不下底栏、搜索与姓名区域冲突，手机六项导航实际排成四行。原版在 `3833e86`。
- 新版：`src/components/InkName.astro` 用 20 条 SVG 蒙版路径逐笔显示马善政，鼠标移入可重播；人像窗光只扫过一次，简讯与栏目依次出现。减少动态模式禁用入场、重播与视差。
- `src/pages/index.astro`：保留 1440px 下 13.5% 左缘，改用连续边距和 48vw 肖像，简讯与照片间距在 1440/1920 分别为 45/60px；导语优先完整首句，标题按可用空间分配说明行。手机书法叠在照片暗部，六项导航两列三行。
- 本地：15 页构建通过，16 个视口回归通过，另测长标题、键盘、减少动态、搜索、日报与翻页入口。`mockups/check_cover.py`、`mockups/proof.py`、`mockups/links_cover.py` 为本机回归脚本。预览 `mockups/颜小二-首页预览.html` 和 `mockups/颜小二-首页动效.mp4`。

## 当前进度（2026-12-05）
- [x] 环境：node 22.23.2 / npm 10.9.8 / gh 已登录 Flycat43
- [x] 风格定案：深色；纸感版样张留在 mockups/ 作参考
- [x] 照片入库：`public/portrait.jpg`（1244×1602）
- [x] Astro 骨架 + 6 个页面全部构建通过
- [x] 首页：整屏照片 + 竖排宋体姓名 + 落款式信息块 + 底部五模块
- [x] 第二轮：照片鼠标视差 / 名字换 900 宋体 / 动效放慢到 2.4s / 新增美学与具身智能
- [x] 姓名改为「颜小二」：马善政毛笔楷书 + 三字错开斜放（-5° / +4° / -3°）
- [x] 新增 `/aesthetics`、`/embodied` 两个「筹备中」页（不留 404）
- [x] 桌面 1440 + 手机 390 验证：无溢出、不切脸、视差与动效实测生效
- [x] ~~名字右侧两块待填写区~~ → 已回退删除
- [x] 简介换成老哥给的那段话；联系方式填真值（邮箱/微信/GitHub）
- [x] 中间空白：照片 46%→52%、简介加宽到 512、名字 172px，左栏撑满
- [x] 内容系统：Markdown 集合 + 文章详情页 + videos/plugins 数据文件 + 更新文档
- [x] 首页底部计数改为自动读取真实数量（01 篇 / 03 条 / 03 个）
- [x] 修掉照片固有比例把整行撑高 57px 的 bug（img 改 absolute 填充）
- [x] **已上线**：https://flycat43.github.io
- [x] 仓库：https://github.com/Flycat43/flycat43.github.io（public，GitHub Actions 自动构建部署）
- [x] 搜索：/search 页 + 首页左上角入口 + 内页顶栏入口，构建时生成 search-index.json，支持标题/正文/标签
- [x] 后台 v1：Pages CMS（.pages.yml）——编辑器太小、无工具栏，弃用
- [x] 后台 v2：Sveltia CMS（public/admin/），全屏 markdown 编辑器 + 工具栏 + 图片上传，用 GitHub 访问令牌登录，无需 OAuth 服务器
- [ ] 等老哥用令牌登录 /admin 验证
- [x] 评论系统：Supabase 邮箱注册/登录 + 评论 + 多级回复 + 删除，全链路 API 与前端实测通过
- [x] Supabase 项目 `ayhqbrasrksoqmprkgez`（东京），表 `comments` + RLS + GRANT，Confirm email 已关
- [x] GitHub Secrets 已配 PUBLIC_SUPABASE_URL / PUBLIC_SUPABASE_ANON_KEY
- [x] 测试数据已清（评论清空、测试文章删除）；Supabase 里 3 个测试用户可手动删
- [x] 访问统计：GoatCounter（无 cookie，3.5KB），site code `yanxiaoer`，全站已注入、后台不统计
- [ ] 等老哥注册 goatcounter（site code 必须填 yanxiaoer），之后才有数据
- [x] 老哥已在后台发布第一篇《VLM数据标注的工作内容》（slug: yanxiaoer-01），评论组件正常挂载
- [x] 文章排版放宽：正文 660→860、页面 940→1040、中文两端对齐、字号 16.5
- [x] **美学栏目上线**：镜头与美学图鉴 473 词 / 19 分类，466 张图本地化（15MB），分类吸顶 + 灯箱放大
- [x] 首页 04 美学从「筹备中」改为「473 个 →」

- [ ] 填真实内容：视频链接 / 插件安装包 / 封面图
- [ ] 可选：绑自有域名；加统计（如 GoatCounter）

## 已拍板的决定
- 视觉：黑 #0b0b0c + 酸绿 #c9f24d 单点强调 + 黑白人像
- 排版：姓名竖排、宋体、900 字重；下方界格短线 + 落款（拼音/身份/联系方式）
- 姓名：颜小二（三个字错开斜放）；字体 Ma Shan Zheng 毛笔楷书，只切这三个字子集（1.7KB）base64 内联
- 正文：系统字体栈（-apple-system / PingFang SC / 微软雅黑），零外部字体请求
- 联系方式：19015345408@163.com / 微信 yanxingche / github.com/Flycat43
- 交互：照片跟随鼠标反向位移（≤7px/轴，scale 1.04，仅鼠标）；名字 hover 重播书写
- 动效：手写入场约 2.2s，hover 加速重播，reduced-motion 下全关
- 底栏：桌面六等分；只有 05 具身智能为筹备中，其他数量由数据自动生成
- 版面：竖排姓名右侧显示 AI 简讯，落款在两者下方，不加占位框
- 技术栈：Astro 5 静态输出，GitHub Pages 托管

## 踩过的坑
- GitHub Actions 用 GITHUB_TOKEN push 的提交**不会触发其他 workflow**（防递归）→ news.yml 里必须显式 `gh workflow run deploy.yml`，并给 `actions: write` 权限
- InfoQ 的 RSS description 是「点击查看原文>」，会被当成摘要 → 抓取时过滤短摘要并去原文页取 meta description
- 正文里又写 `# 标题` → 页面出现两个大标题（老哥的《钱呢？》踩过）；已删源文件里的重复行，并在 `.prose > h1:first-child` 加 `display:none` 兜底
- Google Fonts 在本机/国内拿不到 Noto Serif SC → 用 CSS API 的 `text=` 参数取两字子集 woff2，
  Vite 自动 base64 内联（1.4KB），比全量中文字体（数 MB）靠谱得多
- Astro `<style is:inline>` 里的 `{变量}` 不插值，原样输出 → 必须 `set:html` + 模板字符串
- `document.visibilityState === 'hidden'` 时 requestAnimationFrame 不执行（后台标签）→
  视差直接写 style，别塞进 rAF
- 宋体在黑底发虚：细横线对比过强，降正文亮度到 #e9e9eb + `-webkit-text-stroke: .5px`
- 中文大标题会被按字断行（「做片子」→「做片/子」）→ 词组加 `white-space:nowrap` + `text-wrap:balance`
- 占位提示别渲染进页面，写在 STATUS 里
- A 版列表 4 列 grid 塞 5 个子元素 → 箭头掉行（已修）

## 内容怎么加（已交给老哥）
- 文章：`src/content/posts/` 放 .md，文件名即网址，frontmatter 见 `_tpl-模板.md`
- 视频：`src/data/videos.ts` 加一条
- 插件：文件丢 `public/downloads/`，`src/data/plugins.ts` 填 file
- 完整步骤：`如何更新网站.md`

## 部署方式
- 仓库 `Flycat43/flycat43.github.io`，main 分支
- push 到 main 触发 `.github/workflows/deploy.yml`（withastro/action + deploy-pages）
- 约 40 秒构建完，线上自动更新
- 本地改完：`git add -A && git commit -m "..." && git push`

## 访问统计
- 服务：GoatCounter（开源、无 cookie、免费个人用）
- 脚本：`Base.astro` 里 `data-goatcounter="https://yanxiaoer.goatcounter.com/count"`
- 后台地址：https://yanxiaoer.goatcounter.com（注册后）
- 注册：https://www.goatcounter.com/signup，site code 必须填 `yanxiaoer`
- 百度统计在本机不可达（hm.baidu.com 连接失败），不选

## 评论（Supabase）
- 前端：`src/components/Comments.astro`，挂在 `articles/[...slug].astro` 底部
- 表：`supabase/schema.sql`（建表 + RLS），另需 GRANT 语句（见文档）
- 登录：邮箱+密码，注册即用（Confirm email 已关）
- 多级回复：parent_id 递归渲染，超过两层不再缩进
- 管理：Supabase 控制台 → Table Editor → comments 删评论；Authentication → Users 封人
- 坑：Astro scoped style 不作用于 JS 动态创建的元素 → 评论样式必须 `is:global`

## AI 简讯（/news）
- **简讯**：`/news/`，每天一份，往期按日期切换（`/news/2026-12-12/`）；源文件 `src/content/news/YYYY-MM-DD.md`
- **原始流**：`/news/raw/`，一屏一条滚轮切换，往期条按天分组
- 生成：`scripts/make_brief.py` 调 DeepSeek（deepseek-chat），把当天 93 条重编成导语 + 3–5 板块 + 每条一句话带链接；最多喂 55 条
- 抓取：`scripts/fetch_news.py`，13 个源（量子位/36氪/IT之家/雷峰网/极客公园/InfoQ/钛媒体 + TechCrunch AI/The Verge AI/Hacker News/OpenAI/Hugging Face/Google AI），10 天窗口
- 自动：`.github/workflows/news.yml` 每天 01:00 UTC（北京 9:00）抓取 → 生成简讯 → 提交 → **显式 gh workflow run deploy.yml**
- secret：`DEEPSEEK_API_KEY` 已存仓库 secrets
- 首页 06 模块「简讯」→ `/news/raw/`（翻页播放器）
- **首页红框区**：名字右侧显示当天简讯摘要（首句 + 前 3 条），点进去 `/news/` 看完整简讯；移动端排在简介下方
- **首页内容整体右移（上一版，现行参数见文首）**：左栏 padding-left `clamp(26px,13.5vw,230px)`（名字左缘 4.8% → 13.5%），照片列收窄 `52vw → 48vw` 让位；≤1300px 断点回落到 8vw 防挤压；简讯离照片保持 36–43px

## 美学（图鉴）
- 数据：`src/data/aesthetics.json`（19 分类 / 473 词，来源 ChatGPT Sites 的 cinema 页）
- 图片：`public/aesthetics/`（466 张，SVG 示意 + JPG 示例，共 15MB）
- 页面：`src/pages/aesthetics.astro`，分类锚点吸顶、4→3→2 列响应式、灯箱（ESC/点击关闭）
- 加词条：往 JSON 里加一项，图片丢 `public/aesthetics/`，路径写 `/aesthetics/文件名`

## 下一步
在电脑和手机上确认书法速度、简讯的阅读密度；内容仍通过 /admin/ 的 Sveltia CMS 维护。

## 后台（Sveltia CMS，主用）
- 地址：https://flycat43.github.io/admin/
- 配置：`public/admin/config.yml`，`auth_methods: [token]`
- 登录：点「使用访问令牌登录」，用 GitHub fine-grained PAT（Contents: Read and write）
- 编辑器：全屏 split view + 完整工具栏（标题/粗体/列表/引用/链接/图片）
- 图片上传：`media_folder: public/uploads` → `/uploads/xxx`
- 被弃用：Pages CMS（`.pages.yml` 保留但不再维护，编辑器高度没有配置项）

## 文件位置
- 项目根：`~/Desktop/personal-site`
- 页面：`src/pages/{index,articles/index,videos,plugins,aesthetics,embodied}.astro`
- 布局：`src/layouts/{Base,Page}.astro`；组件：`src/components/Empty.astro`
- 字体：`src/assets/yz-name.woff2`（1.7KB，含「颜小二」三字）
- 照片：`public/portrait.jpg`
- 旧样张：`mockups/a-paper.html`、`mockups/b-dark.html`
- 预览：`cd ~/Desktop/personal-site && npm run dev`（本地 4321）
- 线上截图：`mockups/live-home.png`、`live-articles.png`、`live-plugins.png`
- mockups/ 已加入 .gitignore，不进仓库