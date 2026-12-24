import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.shorts_pipeline.media_gate import validate_media


class MediaGateTests(unittest.TestCase):
    def test_missing_assets_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = validate_media(
                root / "video.mp4", root / "voice.wav",
                root / "captions.srt", root / "original-logo.webp",
            )
            self.assertFalse(result["passed"])
            self.assertGreaterEqual(len(result["errors"]), 4)

    def test_silent_video_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video = root / "video.mp4"
            audio = root / "voice.wav"
            srt = root / "captions.srt"
            logo = root / "logo.webp"
            for path in (video, audio, srt, logo):
                path.write_bytes(b"asset")
            srt.write_text("1\n00:00:00,000 --> 00:00:02,000\nHello\n", encoding="utf-8")
            metadata = {
                "streams": [
                    {"codec_type": "video", "width": 1080, "height": 1920, "duration": "30"}
                ],
                "format": {"duration": "30"},
            }
            with patch("src.shorts_pipeline.media_gate._probe", return_value=metadata):
                result = validate_media(video, audio, srt, logo)
            self.assertFalse(result["passed"])
            self.assertTrue(any("no embedded narration audio" in e for e in result["errors"]))

    def test_narration_source_without_audio_stream_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video, audio, srt, logo = [root / name for name in ("v.mp4", "a.wav", "s.srt", "l.webp")]
            for path in (video, audio, srt, logo):
                path.write_bytes(b"asset")
            srt.write_text("1\\n00:00:00,000 --> 00:00:30,000\\nHello\\n", encoding="utf-8")
            video_metadata = {
                "streams": [
                    {"codec_type": "video", "width": 1080, "height": 1920, "duration": "30"},
                    {"codec_type": "audio", "codec_name": "aac"},
                ],
                "format": {"duration": "30"},
            }
            audio_metadata = {"streams": [], "format": {"duration": "0"}}
            with patch("src.shorts_pipeline.media_gate._probe", side_effect=[video_metadata, audio_metadata]):
                result = validate_media(video, audio, srt, logo)
            self.assertFalse(result["passed"])
            self.assertTrue(any("Narration source file has no audio stream" in e for e in result["errors"]))


    def test_audio_duration_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video, audio, srt, logo = [root / name for name in ("v.mp4", "a.wav", "s.srt", "l.webp")]
            for path in (video, audio, srt, logo):
                path.write_bytes(b"asset")
            srt.write_text("1\\n00:00:00,000 --> 00:00:30,000\\nHello\\n", encoding="utf-8")
            video_metadata = {
                "streams": [
                    {"codec_type": "video", "width": 1080, "height": 1920, "duration": "30"},
                    {"codec_type": "audio", "codec_name": "aac"},
                ],
                "format": {"duration": "30"},
            }
            audio_metadata = {
                "streams": [{"codec_type": "audio", "codec_name": "pcm_s16le", "duration": "20"}],
                "format": {"duration": "20"},
            }
            with patch("src.shorts_pipeline.media_gate._probe", side_effect=[video_metadata, audio_metadata]):
                result = validate_media(video, audio, srt, logo)
            self.assertFalse(result["passed"])
            self.assertTrue(any("durations differ" in e for e in result["errors"]))

    def test_valid_asset_metadata_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video, audio, srt, logo = [root / name for name in ("v.mp4", "a.wav", "s.srt", "l.webp")]
            for path in (video, audio, srt, logo):
                path.write_bytes(b"asset")
            srt.write_text("1\n00:00:00,000 --> 00:00:30,000\nHello\n", encoding="utf-8")
            metadata = {
                "streams": [
                    {"codec_type": "video", "width": 1080, "height": 1920, "duration": "30"},
                    {"codec_type": "audio", "codec_name": "aac"},
                ],
                "format": {"duration": "30"},
            }
            with patch("src.shorts_pipeline.media_gate._probe", return_value=metadata):
                result = validate_media(video, audio, srt, logo)
            self.assertTrue(result["passed"], result["errors"])


if __name__ == "__main__":
    unittest.main()
