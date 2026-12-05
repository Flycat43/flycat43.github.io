// 插件 / 工具列表：加一个就复制一段，改完保存
// file 填下载地址：把文件丢进 public/downloads/，这里写 /downloads/文件名
// file 留空 = 按钮显示「待上传」
export type Plugin = {
  name: string;
  kind: string;
  ver: string;
  desc: string;
  date: string;
  size: string;
  file?: string;
  /** 源码仓库，可选 */
  repo?: string;
};

export const plugins: Plugin[] = [
  {
    name: '网页正文导出',
    kind: 'Chrome 扩展',
    ver: 'v0.3.1',
    desc: '一键把网页正文抓成 Markdown，去掉导航和广告。',
    date: '2026.11',
    size: '182 KB',
    file: '',
  },
  {
    name: '字幕轴对齐',
    kind: '命令行脚本',
    ver: 'v1.1.0',
    desc: '按音频静音段自动重排 SRT 时间轴，需要 python3。',
    date: '2026.10',
    size: '24 KB',
    file: '',
  },
  {
    name: '口播卡点标记模板',
    kind: '剪映模板',
    ver: 'v1.0',
    desc: '12 个常用节奏点，导入即用。',
    date: '2026.09',
    size: '1.2 MB',
    file: '',
  },
];
