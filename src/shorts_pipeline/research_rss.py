"""Collect candidate topics from public RSS feeds without paid APIs.

This creates a research queue, not verified factual scripts. Editors must verify
claims against original reporting before production.
"""
from __future__ import annotations

import argparse
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

FEEDS = {
    "NASA": "https://www.nasa.gov/feed/",
    "ScienceDaily": "https://www.sciencedaily.com/rss/top/science.xml",
    "MIT News": "https://news.mit.edu/rss/feed",
    "Nature": "https://www.nature.com/subjects/scientific-community.rss",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
}
USER_AGENT = "NICEPOST-WORLD-ResearchBot/1.0 (+https://github.com/nicepostworld-rgb/-nicepost-world-automation)"


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", value or "")).strip()


def collect() -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for publisher, url in FEEDS.items():
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                root = ET.fromstring(response.read())
            for node in root.findall(".//item")[:12]:
                title = clean(node.findtext("title", ""))
                link = clean(node.findtext("link", ""))
                summary = clean(node.findtext("description", ""))
                published = clean(node.findtext("pubDate", ""))
                if title and link.startswith("http"):
                    items.append({
                        "publisher": publisher,
                        "title": title,
                        "url": link,
                        "published": published,
                        "summary": summary[:700],
                        "status": "UNVERIFIED_CANDIDATE",
                    })
            # Atom feeds: decide per-feed, not based on items collected from prior feeds.
            ns = {"a": "http://www.w3.org/2005/Atom"}
            if not root.findall(".//item"):
                for entry in root.findall(".//a:entry", ns)[:12]:
                    title = clean(entry.findtext("a:title", "", ns))
                    summary = clean(entry.findtext("a:summary", "", ns))
                    link_node = entry.find("a:link", ns)
                    link = link_node.get("href", "") if link_node is not None else ""
                    if title and link.startswith("http"):
                        items.append({
                            "publisher": publisher, "title": title, "url": link,
                            "published": clean(entry.findtext("a:updated", "", ns)),
                            "summary": summary[:700],
                            "status": "UNVERIFIED_CANDIDATE",
                        })
        except Exception as exc:
            items.append({
                "publisher": publisher, "title": "FEED_FETCH_FAILED",
                "url": url, "published": "", "summary": str(exc)[:300],
                "status": "SOURCE_UNAVAILABLE",
            })
    # De-duplicate by normalized title while preserving publisher order.
    seen: set[str] = set()
    unique = []
    for item in items:
        key = re.sub(r"[^a-z0-9]+", "", item["title"].lower())
        if key and key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("research/daily-topic-queue.json"))
    args = parser.parse_args()
    items = collect()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "purpose": "Topic discovery only; not fact-checked and not approved for production.",
        "items": items,
    }
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Collected {len(items)} candidate records; none are marked fact-checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
