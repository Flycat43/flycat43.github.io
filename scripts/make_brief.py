#!/usr/bin/env python3
"""把当天抓到的资讯重新编辑成一份简报，写入 src/content/news/YYYY-MM-DD.md。"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

CST = timezone(timedelta(hours=8))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEWS = os.path.join(ROOT, "src/data/news.json")
OUTDIR = os.path.join(ROOT, "src/content/news")

MAX_ITEMS = 55  # 喂给模型的条目上限


def load_items():
    data = json.load(open(NEWS, encoding="utf-8"))
    items = data["items"]
    now = datetime.now(CST)
    today = now.strftime("%Y-%m-%d")
    same_day = [i for i in items if i["date"][:10] == today]
    if len(same_day) >= 12:
        return same_day, today
    # 今天还没攒够（比如早上 9 点刚跑），用最近 24 小时
    cutoff = now - timedelta(hours=26)
    recent = [i for i in items if datetime.fromisoformat(i["date"]) >= cutoff]
    return recent or items[:40], today


def build_prompt(items):
    lines = []
    for idx, it in enumerate(items[:MAX_ITEMS], 1):
        line = f"{idx}. [{it['source']}] {it['title']}"
        if it["summary"]:
            line += f"｜{it['summary'][:160]}"
        line += f"\n   URL: {it['link']}"
        lines.append(line)
    body = "\n".join(lines)

    return f"""你是 AI 行业编辑，负责给一个中文技术博客写每日 AI 简讯。下面是今天抓到的 {len(items)} 条资讯。

请把它们重新组织成一份简报，要求：

1. 开头 2-3 句导语，点出今天真正的主线（哪家公司、哪类技术、什么趋势），不要"今天AI圈很热闹"这种空话。
2. 按主题分 3-5 个板块，板块名按当天内容自己定（例如「大模型与产品」「行业与资本」「开源与技术」「海外动态」「研究前沿」），不要硬凑板块。
3. 每个板块 3-6 条，每条一行，格式严格为：
   - **简短标题** —— 一句话说清发生了什么、意味着什么（不超过 55 字）。[原文](URL)
4. 只能使用下面条目里的信息，不要编造没有的事实、数字和引语。摘要里没提到的细节不要写。
5. 语言克制，不用「重磅」「炸裂」「颠覆」这类营销词，也不要用感叹号。
6. 最后一行用 `---` 结尾，不要写总结陈词。

条目：

{body}

直接输出 Markdown 正文（不要重复标题，不要加代码块围栏）。"""


def call_deepseek(prompt: str) -> str:
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not key:
        raise SystemExit("缺少 DEEPSEEK_API_KEY")

    payload = json.dumps({
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "你是克制、准确的中文科技编辑，擅长把碎片信息重新组织成有主线的简报。"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 2600,
    }).encode()

    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        out = json.load(r)
    return out["choices"][0]["message"]["content"].strip()


def main():
    items, day = load_items()
    if not items:
        print("没有条目，跳过", file=sys.stderr)
        return

    print(f"用 {len(items)} 条生成简报（{day}）...", file=sys.stderr)
    body = call_deepseek(build_prompt(items))

    # 去掉模型可能加的代码块围栏
    body = re.sub(r"^```(?:markdown)?\s*", "", body)
    body = re.sub(r"\s*```$", "", body).strip()

    os.makedirs(OUTDIR, exist_ok=True)
    d = datetime.strptime(day, "%Y-%m-%d")
    title = f"AI 简讯 · {d.month} 月 {d.day} 日"
    path = os.path.join(OUTDIR, f"{day}.md")

    front = f"""---
title: {title}
date: {day}
count: {len(items)}
---

"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(front + body + "\n")

    print(f"写入 {path}（{len(body)} 字）", file=sys.stderr)


if __name__ == "__main__":
    main()
