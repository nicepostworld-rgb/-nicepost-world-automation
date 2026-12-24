"""Run script and rendered-media checks as one fail-closed release gate."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .quality_gate import validate_script
from .media_gate import validate_media


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--audio", type=Path, required=True)
    parser.add_argument("--subtitles", type=Path, required=True)
    parser.add_argument("--logo", type=Path, default=Path("assets/nicepost-world-logo.webp"))
    args = parser.parse_args()

    try:
        script_data = json.loads(args.script.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        report = {"passed": False, "script": {"passed": False, "errors": [str(exc)]}, "media": None}
        print(json.dumps(report, indent=2))
        return 2

    script_result = validate_script(script_data)
    media_result = validate_media(args.video, args.audio, args.subtitles, args.logo)
    passed = script_result.passed and media_result["passed"]
    report = {
        "passed": passed,
        "release_status": "READY_FOR_HUMAN_FINAL_REVIEW" if passed else "BLOCKED",
        "script": script_result.to_dict(),
        "media": media_result,
        "notice": "Passing technical gates does not prove factual accuracy, voice quality, logo authenticity, or subtitle synchronization.",
    }
    print(json.dumps(report, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
