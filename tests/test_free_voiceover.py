import unittest
from pathlib import Path

from src.shorts_pipeline.free_voiceover import build_command


class FreeVoiceoverTests(unittest.TestCase):
    def test_builds_local_espeak_command(self):
        command = build_command(
            "/usr/bin/espeak-ng", "Hello world", Path("voice.wav")
        )
        self.assertEqual(command[0], "/usr/bin/espeak-ng")
        self.assertIn("-w", command)
        self.assertEqual(command[-1], "Hello world")

    def test_rejects_empty_narration(self):
        with self.assertRaises(ValueError):
            build_command("espeak-ng", "  ", Path("voice.wav"))

    def test_rejects_invalid_speed(self):
        with self.assertRaises(ValueError):
            build_command("espeak-ng", "Hello", Path("voice.wav"), speed=20)

    def test_rejects_invalid_pitch(self):
        with self.assertRaises(ValueError):
            build_command("espeak-ng", "Hello", Path("voice.wav"), pitch=120)


if __name__ == "__main__":
    unittest.main()
