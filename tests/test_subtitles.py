import unittest

from src.shorts_pipeline.subtitles import build_srt


class SubtitleTests(unittest.TestCase):
    def test_creates_numbered_srt_cues(self):
        result = build_srt("One two three four five six", 6, words_per_caption=3)
        self.assertIn("00:00:00,000 --> 00:00:03,000", result)
        self.assertIn("One two three", result)
        self.assertIn("six", result)

    def test_empty_narration_rejected(self):
        with self.assertRaises(ValueError):
            build_srt("", 20)


if __name__ == "__main__":
    unittest.main()
