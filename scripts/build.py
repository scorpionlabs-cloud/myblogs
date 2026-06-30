#!/usr/bin/env python3
from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "posts.json"
PUBLIC = ROOT / "public"
ASSETS = ROOT / "assets"


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def render_tags(tags: list[str]) -> str:
    return "".join(f'<span class="tag">{esc(tag)}</span>' for tag in tags)


def render_post(post: dict) -> str:
    tags = post.get("tags") or []
    date = post.get("date") or ""
    summary = post.get("summary") or ""
    date_html = f'<time datetime="{esc(date)}">{esc(date)}</time>' if date else ""
    summary_html = f'<p>{esc(summary)}</p>' if summary else ""
    return f"""
      <article class="card">
        <div class="meta">{date_html}</div>
        <h2><a href="{esc(post.get('url'))}" rel="noopener noreferrer" target="_blank">{esc(post.get('title'))}</a></h2>
        {summary_html}
        <div class="tags">{render_tags(tags)}</div>
      </article>
    """


def main() -> None:
    posts = json.loads(DATA.read_text(encoding="utf-8"))
    PUBLIC.mkdir(exist_ok=True)
    (PUBLIC / "assets").mkdir(exist_ok=True)
    (PUBLIC / "assets" / "style.css").write_text((ASSETS / "style.css").read_text(encoding="utf-8"), encoding="utf-8")

    cards = "\n".join(render_post(post) for post in posts)
    updated = datetime.utcnow().strftime("%Y-%m-%d")
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LinkedIn Articles</title>
  <meta name="description" content="A curated archive of LinkedIn articles and blog posts.">
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
  <main class="shell">
    <header class="hero">
      <p class="eyebrow">LinkedIn archive</p>
      <h1>Articles & Blogs</h1>
      <p class="lead">A curated collection of professional writing originally published on LinkedIn.</p>
    </header>
    <section class="grid" aria-label="Articles">
      {cards}
    </section>
    <footer>
      Last generated: {esc(updated)} · Built for GitHub Pages
    </footer>
  </main>
</body>
</html>
"""
    (PUBLIC / "index.html").write_text(html_doc, encoding="utf-8")
    print(f"Built {PUBLIC / 'index.html'} with {len(posts)} posts")


if __name__ == "__main__":
    main()
