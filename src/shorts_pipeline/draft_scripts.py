"""Create editorial script drafts from RSS briefs without inventing verified facts.

Every generated script remains blocked from production until its claims are
checked against primary sources and an editor explicitly approves it.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:64] or "topic"


def build_draft(brief: dict) -> dict:
    title = str(brief.get("title", "Untitled topic")).strip()
    summary = str(brief.get("source_summary", "")).strip()
    publisher = str(brief.get("source_publisher", "")).strip()
    url = str(brief.get("source_url", "")).strip()
    safe_title = title.rstrip(".")
    scenes = [
        {"role": "hook", "text": f"What should we know about {safe_title}?", "needs_editorial_rewrite": True},
        {"role": "context", "text": f"{publisher} reported this topic. The original source summary says: {summary}" if summary else f"{publisher} listed this topic, but the source summary is missing.", "needs_fact_check": True},
        {"role": "evidence", "text": "Add the exact finding, measurement, date, and primary-source evidence here.", "placeholder": True},
        {"role": "context_and_limits", "text": "Explain what the evidence does and does not show. Add limitations and independent confirmation.", "placeholder": True},
        {"role": "close", "text": "The key takeaway: explain why this matters, without overstating the evidence.", "needs_editorial_rewrite": True},
    ]
    return {
        "title": title,
        "language": "English",
        "format": "vertical_short_video",
        "target_seconds": 35,
        "source_publisher": publisher,
        "sources": [{"url": url, "role": "discovery_only", "verified": False}] if url else [],
        "claims": [],
        "scenes": scenes,
        "narration": "",
        "approval_status": "DRAFT_NEEDS_FACT_CHECK_AND_EDITOR",
        "approved_for_production": False,
        "publishable": False,
        "blocking_reasons": [
            "Discovery RSS item is not primary-source verification.",
            "No factual claims have been independently checked.",
            "Narration is an editorial outline, not a finished voice script.",
            "Human editorial approval is required before production.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("brief_dir", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("content/drafts"))
    parser.add_argument("--limit", type=int, default=15)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for path in sorted(args.brief_dir.glob("*.json")):
        brief = json.loads(path.read_text(encoding="utf-8"))
        if brief.get("approved_for_production") is True:
            continue
        draft = build_draft(brief)
        target = args.output_dir / (slug(draft["title"]) + ".json")
        target.write_text(json.dumps(draft, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
        count += 1
        if count >= args.limit:
            break
    print(f"Created {count} editorial drafts. All remain blocked from production.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
