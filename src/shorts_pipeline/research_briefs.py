"""Turn RSS candidates into clearly labeled research briefs, never publishable scripts."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:64] or "topic"


def make_brief(item: dict) -> dict:
    title = str(item.get("title", "")).strip()
    summary = str(item.get("summary", "")).strip()
    url = str(item.get("url", "")).strip()
    return {
        "title": title,
        "language": "English",
        "source_publisher": item.get("publisher", ""),
        "source_url": url,
        "source_summary": summary,
        "research_questions": [
            "What is the original study, dataset, announcement, or primary source?",
            "What exactly was measured or demonstrated, and what are the limitations?",
            "Can the key claim be independently confirmed by a second reliable source?",
            "What context would prevent a misleading or exaggerated interpretation?",
        ],
        "script_outline": [
            "Hook: introduce the verified discovery or surprising result.",
            "Context: explain what researchers investigated and why.",
            "Evidence: describe the primary-source finding with accurate caveats.",
            "Meaning: explain what the result does and does not mean.",
            "Close: one memorable takeaway.",
        ],
        "claims": [],
        "narration": "",
        "approved_for_production": False,
        "status": "RESEARCH_REQUIRED_NOT_FOR_PRODUCTION",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("queue", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("research/briefs"))
    parser.add_argument("--limit", type=int, default=15)
    args = parser.parse_args()
    data = json.loads(args.queue.read_text(encoding="utf-8"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for item in data.get("items", []):
        if item.get("status") != "UNVERIFIED_CANDIDATE" or not item.get("url"):
            continue
        brief = make_brief(item)
        name = slug(brief["title"]) + ".json"
        (args.output_dir / name).write_text(
            json.dumps(brief, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8"
        )
        count += 1
        if count >= args.limit:
            break
    print(f"Created {count} research briefs. They are not verified or approved for production.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
