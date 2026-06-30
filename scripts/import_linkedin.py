#!/usr/bin/env python3
"""Import LinkedIn article metadata into data/posts.json.

This script intentionally avoids scraping LinkedIn. Feed it a CSV created from
public article links or from your own LinkedIn data export.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def split_tags(value: str | None) -> list[str]:
    if not value:
        return []
    return [tag.strip() for tag in value.replace(";", ",").split(",") if tag.strip()]


def read_csv(path: Path) -> list[dict[str, Any]]:
    posts: list[dict[str, Any]] = []
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise SystemExit(f"No CSV header found in {path}")
        fields = {name.strip().lower(): name for name in reader.fieldnames}
        if "title" not in fields or "url" not in fields:
            raise SystemExit("CSV must contain at least: title,url")

        for row in reader:
            title = (row.get(fields["title"]) or "").strip()
            url = (row.get(fields["url"]) or "").strip()
            if not title or not url:
                continue
            post = {
                "title": title,
                "url": url,
                "date": (row.get(fields.get("date", ""), "") or "").strip(),
                "summary": (row.get(fields.get("summary", ""), "") or "").strip(),
                "tags": split_tags(row.get(fields.get("tags", ""), "")),
            }
            posts.append(post)
    return sorted(posts, key=lambda p: p.get("date", ""), reverse=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build posts.json from a LinkedIn article CSV.")
    parser.add_argument("--csv", required=True, type=Path, help="CSV with title,url,date,summary,tags")
    parser.add_argument("--out", default=Path("data/posts.json"), type=Path, help="Output JSON path")
    args = parser.parse_args()

    posts = read_csv(args.csv)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(posts)} posts to {args.out}")


if __name__ == "__main__":
    main()
