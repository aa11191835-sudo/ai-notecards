#!/usr/bin/env python3
"""content/*.md -> docs/*.html"""
import html, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs"
CSS = """:root{--bg:#fff;--ink:#17233f;--line:#c9d6ee;--mark:#ffe36e;color-scheme:light}
@media(prefers-color-scheme:dark){:root{--bg:#111a2e;--ink:#e8eefc;--line:#33446b;--mark:#6b5a00;color-scheme:dark}}
body{margin:0 auto;max-width:44rem;padding:2rem 1.2rem;background:var(--bg);color:var(--ink);font:17px/1.8 "Noto Sans TC",system-ui,sans-serif}
a{color:inherit;text-underline-offset:4px}h1{line-height:1.35}
h2{font-size:1.2rem;margin-top:2rem;background:linear-gradient(transparent 60%,var(--mark) 60%);display:inline-block}
.card{display:block;border:1px solid var(--line);border-top:6px solid var(--line);padding:0 1.2rem;margin:1rem 0;text-decoration:none}
.card:hover,.card:focus-visible{border-top-color:var(--mark)}small{opacity:.75}code{border:1px solid var(--line);padding:0 .3em}"""

def page(title, body):
    return (f'<!doctype html><html lang="zh-Hant"><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{CSS}</style><body>{body}</body></html>')

def inline(s, titles):
    s = html.escape(s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[\[(.+?)\]\]", lambda m: f'<a href="{m[1]}.html">{titles[m[1]]}</a>'
               if m[1] in titles else sys.exit(f"找不到站內連結：{m[1]}"), s)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)

def render(text, titles):
    out, tag = [], None
    for line in text.splitlines():
        m = re.match(r"(- |\d+\. )(.*)", line)
        new = None if not m else ("ul" if m[1] == "- " else "ol")
        if new != tag:
            if tag: out.append(f"</{tag}>")
            if new: out.append(f"<{new}>")
            tag = new
        if m: out.append(f"<li>{inline(m[2], titles)}</li>")
        elif line.startswith("## "): out.append(f"<h2>{inline(line[3:], titles)}</h2>")
        elif line.strip(): out.append(f"<p>{inline(line, titles)}</p>")
    if tag: out.append(f"</{tag}>")
    return "\n".join(out)

notes = {}
for f in sorted((ROOT / "content").glob("*.md")):
    parts = f.read_text(encoding="utf-8").split("---", 2)
    if len(parts) < 3: sys.exit(f"{f.name} 缺少 frontmatter")
    meta = dict(l.split(": ", 1) for l in parts[1].strip().splitlines() if ": " in l)
    missing = {"title", "summary", "tag", "date", "source"} - meta.keys()
    if missing: sys.exit(f"{f.name} 缺欄位：{missing}")
    notes[f.stem] = (meta, parts[2])

titles = {k: html.escape(v[0]["title"]) for k, v in notes.items()}
OUT.mkdir(exist_ok=True)
for f in OUT.glob("*.html"):
    if f.stem != "index" and f.stem not in notes:
        f.unlink()
(OUT / ".nojekyll").touch()
cards = ""
for slug, (m, body) in sorted(notes.items(), key=lambda x: x[1][0]["date"], reverse=True):
    e = {k: html.escape(v) for k, v in m.items()}
    info = f'<small>{e["tag"]}｜更新 {e["date"]}</small>'
    (OUT / f"{slug}.html").write_text(page(m["title"],
        f'<a href="index.html">回到所有筆記</a><h1>{e["title"]}</h1>{info}{render(body, titles)}'
        f'<p><small>資料來源：<a href="{e["source"]}">{e["source"]}</a></small></p>'), encoding="utf-8")
    cards += f'<a class="card" href="{slug}.html"><h3>{e["title"]}</h3><p>{e["summary"]}</p><p>{info}</p></a>'
(OUT / "index.html").write_text(page("AI 實戰筆記卡",
    f"<h1>AI 實戰筆記卡</h1><p>一張卡解決一個問題，讀完就能動手。</p>{cards}"), encoding="utf-8")
print(f"完成：{len(notes)} 篇筆記")
