import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.shorts_pipeline.release_gate import main


class ReleaseGateTests(unittest.TestCase):
    def test_invalid_script_returns_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / "script.json"
            script.write_text(json.dumps({"title": "", "approved_for_production": False}), encoding="utf-8")
            with patch("sys.argv", [
                "release_gate", str(script), "--video", str(root / "v.mp4"),
                "--audio", str(root / "a.wav"), "--subtitles", str(root / "s.srt"),
                "--logo", str(root / "logo.webp"),
            ]):
                self.assertEqual(main(), 1)


if __name__ == "__main__":
    unittest.main()
