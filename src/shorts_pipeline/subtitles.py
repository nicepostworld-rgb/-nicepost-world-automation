"""Create simple word-group SRT subtitles from approved narration text.

Timing is estimated from word count and target duration. Review synchronization
against the actual voice track before publishing.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def timestamp(seconds: float) -> str:
    millis = max(0, round(seconds * 1000))
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def build_srt(narration: str, duration: float, words_per_caption: int = 5) -> str:
    words = re.findall(r"\\S+", narration.strip())
    if not words:
        raise ValueError("Narration is empty.")
    if duration <= 0 or words_per_caption < 1:
        raise ValueError("Duration and words_per_caption must be positive.")
    groups = [words[i:i + words_per_caption] for i in range(0, len(words), words_per_caption)]
    total_words = len(words)
    output = []
    elapsed_words = 0
    for index, group in enumerate(groups, start=1):
        start = duration * elapsed_words / total_words
        elapsed_words += len(group)
        end = duration * elapsed_words / total_words
        output.extend([str(index), f"{timestamp(start)} --> {timestamp(end)}", " ".join(group), ""])
    return "\\n".join(output).rstrip() + "\\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("--duration", type=float, help="Actual narration duration in seconds")
    parser.add_argument("--output", type=Path, default=Path("renders/captions.srt"))
    args = parser.parse_args()
    data = json.loads(args.script.read_text(encoding="utf-8"))
    duration = args.duration or float(data.get("target_seconds", 30))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build_srt(data.get("narration", ""), duration), encoding="utf-8")
    print(f"Created subtitle draft: {args.output}")
    print("Timing is estimated; synchronize against the final narration before publishing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
