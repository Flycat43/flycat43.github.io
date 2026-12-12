#!/usr/bin/env python3
"""抓 AI 资讯，生成 src/data/news.json。只用标准库，GitHub Actions 直接跑。"""
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

CST = timezone(timedelta(hours=8))

# 专门 AI 源：全部收
AI_FEEDS = [
    ("量子位", "https://www.qbitai.com/feed/"),
    ("TechCrunch", "https://techcrunch.com/category/artificial-intelligence/feed/"),
    ("The Verge", "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"),
    ("Hacker News", "https://hnrss.org/newest?q=AI&count=20"),
    ("OpenAI", "https://openai.com/news/rss.xml"),
    ("Hugging Face", "https://huggingface.co/blog/feed.xml"),
    ("Google AI", "https://blog.google/technology/ai/rss/"),
]
# 综合科技源：按关键词过滤
MIXED_FEEDS = [
    ("36氪", "https://www.36kr.com/feed"),
    ("IT之家", "https://www.ithome.com/rss/"),
    ("雷峰网", "https://www.leiphone.com/feed"),
    ("极客公园", "https://www.geekpark.net/rss"),
    ("InfoQ", "https://www.infoq.cn/feed"),
    ("钛媒体", "https://www.tmtpost.com/rss"),
]

KEYWORDS = [
    "ai", "人工智能", "大模型", "大语言", "llm", "gpt", "claude", "gemini", "llama",
    "openai", "anthropic", "deepseek", "英伟达", "nvidia", "算力", "芯片", "gpu",
    "智能体", "agent", "多模态", "aigc", "sora", "文生图", "文生视频", "生成式",
    "机器人", "具身", "自动驾驶", "通义", "豆包", "kimi", "智谱", "月之暗面",
    "神经网络", "transformer", "训练", "推理", "开源模型", "hugging face", "midjourney",
]

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()


def strip_html(s: str) -> str:
    s = re.sub(r"<script.*?</script>", " ", s or "", flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = (s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<")
          .replace("&gt;", ">").replace("&quot;", '"').replace("&#39;", "'").replace("&hellip;", "…"))
    return re.sub(r"\s+", " ", s).strip()


def parse_date(raw: str):
    raw = (raw or "").strip()
    if not raw:
        return None
    try:
        d = parsedate_to_datetime(raw)
        if d.tzinfo is None:
            d = d.replace(tzinfo=CST)
        return d.astimezone(CST)
    except Exception:
        pass
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M:%S"):
        try:
            d = datetime.strptime(raw, fmt)
            if d.tzinfo is None:
                d = d.replace(tzinfo=CST)
            return d.astimezone(CST)
        except Exception:
            continue
    return None


def parse_feed(blob: bytes):
    """兼容 RSS 2.0 与 Atom。返回 [(title, link, date, summary)]"""
    out = []
    try:
        root = ET.fromstring(blob)
    except Exception as e:
        print(f"  解析失败: {e}", file=sys.stderr)
        return out

    ns = {"a": "http://www.w3.org/2005/Atom"}

    for item in root.iter("item"):
        title = strip_html(item.findtext("title") or "")
        link = (item.findtext("link") or "").strip()
        if not link:
            g = item.find("{http://www.w3.org/2005/Atom}link")
            link = g.get("href") if g is not None else ""
        date = parse_date(item.findtext("pubDate") or item.findtext("{http://purl.org/dc/elements/1.1/}date") or "")
        desc = strip_html(item.findtext("description") or "")
        out.append((title, link, date, desc))

    for entry in root.iter("{http://www.w3.org/2005/Atom}entry"):
        title = strip_html(entry.findtext("a:title", namespaces=ns) or "")
        link = ""
        for l in entry.findall("a:link", ns):
            if l.get("rel") in (None, "alternate"):
                link = l.get("href") or ""
                break
        date = parse_date(entry.findtext("a:published", namespaces=ns) or entry.findtext("a:updated", namespaces=ns) or "")
        desc = strip_html(entry.findtext("a:summary", namespaces=ns) or entry.findtext("a:content", namespaces=ns) or "")
        out.append((title, link, date, desc))

    return out


def fetch_meta_desc(url: str) -> str:
    """RSS 没摘要时，去原文页抓 meta description。"""
    try:
        html = fetch(url).decode("utf-8", "ignore")[:300000]
        for pat in (
            r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)',
            r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\']([^"\']+)',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']description["\']',
        ):
            m = re.search(pat, html, re.I)
            if m:
                txt = strip_html(m.group(1))
                if len(txt) > 20:
                    return txt
    except Exception:
        pass
    return ""


def is_ai(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in KEYWORDS)


def main():
    items = []
    seen_links = set()
    seen_titles = set()

    def add(source, title, link, date, desc, require_kw):
        if not title or not link:
            return
        if link in seen_links:
            return
        key = re.sub(r"\s+", "", title)[:40]
        if key in seen_titles:
            return
        if require_kw and not is_ai(title + " " + desc):
            return
        if date is None:
            date = datetime.now(CST)
        if (datetime.now(CST) - date).days > 10:
            return
        seen_links.add(link)
        seen_titles.add(key)
        if len(desc) < 20 or desc.strip() in ("点击查看原文>", "阅读原文", "查看原文"):
            desc = ""
        summary = desc[:220] + ("…" if len(desc) > 220 else "")
        items.append({
            "title": title,
            "link": link,
            "source": source,
            "date": date.isoformat(),
            "summary": summary,
            "lang": "zh" if re.search(r"[\u4e00-\u9fff]", title) else "en",
        })

    for name, url in AI_FEEDS:
        for attempt in (1, 2):
            try:
                print(f"抓取 {name} ...", file=sys.stderr)
                for t, l, d, s in parse_feed(fetch(url)):
                    add(name, t, l, d, s, require_kw=False)
                break
            except Exception as e:
                print(f"  {name} 第{attempt}次失败: {e}", file=sys.stderr)

    for name, url in MIXED_FEEDS:
        try:
            print(f"抓取 {name} ...", file=sys.stderr)
            for t, l, d, s in parse_feed(fetch(url)):
                add(name, t, l, d, s, require_kw=True)
        except Exception as e:
            print(f"  {name} 失败: {e}", file=sys.stderr)

    # 没摘要的，去原文页兜底（最多补 30 条，别把 CI 拖太久）
    need = [i for i in items if not i["summary"]][:30]
    if need:
        print(f"补摘要 {len(need)} 条 ...", file=sys.stderr)
        for i in need:
            i["summary"] = fetch_meta_desc(i["link"])[:220]

    # 新的在前
    items.sort(key=lambda x: x["date"], reverse=True)
    # 只留最近 10 天，最多 240 条
    cutoff = datetime.now(CST) - timedelta(days=10)
    items = [i for i in items if datetime.fromisoformat(i["date"]) >= cutoff][:240]

    out = {
        "updated": datetime.now(CST).isoformat(timespec="seconds"),
        "items": items,
    }
    path = "src/data/news.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    print(f"共 {len(items)} 条 -> {path}", file=sys.stderr)
    sources = {}
    for i in items:
        sources[i["source"]] = sources.get(i["source"], 0) + 1
    print("来源分布:", sources, file=sys.stderr)


if __name__ == "__main__":
    main()
