"""Validate a script JSON file before it enters production."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .quality_gate import validate_script


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path, help="Path to a Shorts script JSON file")
    args = parser.parse_args()

    try:
        script = json.loads(args.script.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"passed": False, "errors": [str(exc)], "warnings": []}, indent=2))
        return 2

    result = validate_script(script)
    print(json.dumps(result.to_dict(), indent=2))
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
