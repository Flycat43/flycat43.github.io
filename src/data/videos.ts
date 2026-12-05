// 视频列表：加一条就复制一段，改完保存
// href 填 B站/抖音的完整链接；本地视频填 /videos/文件名.mp4
export type Video = {
  platform: string;
  title: string;
  dur: string;
  date: string;
  href: string;
  /** 封面图，放 public/covers/ 下，例：/covers/xxx.jpg */
  cover?: string;
};

export const videos: Video[] = [
  {
    platform: 'Bilibili',
    title: '用一个例子讲清楚：模型为什么会「胡说」',
    dur: '3:42',
    date: '2026.11.24',
    href: '#',
  },
  {
    platform: '抖音',
    title: '数据标注到底在标什么（60 秒版）',
    dur: '1:08',
    date: '2026.11.15',
    href: '#',
  },
  {
    platform: '本地',
    title: '从分镜到成片：一条片子的完整流程',
    dur: '8:15',
    date: '2026.10.30',
    href: '#',
  },
];
