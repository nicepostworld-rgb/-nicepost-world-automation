"""Generate a no-cost local English draft voiceover with eSpeak NG.

This is a robotic system TTS fallback, not a voice clone and not a match for
the supplied voice reference. It runs locally wherever espeak-ng is installed.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def build_command(
    executable: str,
    text: str,
    output: Path,
    *,
    voice: str = "en-us+m3",
    speed: int = 145,
    pitch: int = 35,
    amplitude: int = 160,
) -> list[str]:
    if not text.strip():
        raise ValueError("Narration text must not be empty.")
    if not 80 <= speed <= 300:
        raise ValueError("Speed must be between 80 and 300 words per minute.")
    if not 0 <= pitch <= 99:
        raise ValueError("Pitch must be between 0 and 99.")
    if not 0 <= amplitude <= 200:
        raise ValueError("Amplitude must be between 0 and 200.")
    return [
        executable, "-v", voice, "-s", str(speed), "-p", str(pitch),
        "-a", str(amplitude), "-w", str(output), text,
    ]


def synthesize(
    text: str,
    output: str | Path,
    *,
    voice: str = "en-us+m3",
    speed: int = 145,
    pitch: int = 35,
    amplitude: int = 160,
) -> Path:
    executable = shutil.which("espeak-ng")
    if not executable:
        raise RuntimeError(
            "eSpeak NG is not installed. On Ubuntu/Debian run: "
            "sudo apt-get install espeak-ng"
        )
    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    command = build_command(
        executable, text, destination, voice=voice, speed=speed,
        pitch=pitch, amplitude=amplitude,
    )
    subprocess.run(command, check=True)
    if not destination.is_file() or destination.stat().st_size == 0:
        raise RuntimeError("eSpeak NG did not create a usable WAV file.")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path, help="JSON script with a narration field")
    parser.add_argument("--output", type=Path, default=Path("renders/voiceover-draft.wav"))
    parser.add_argument("--voice", default="en-us+m3")
    parser.add_argument("--speed", type=int, default=145)
    parser.add_argument("--pitch", type=int, default=35)
    parser.add_argument("--amplitude", type=int, default=160)
    args = parser.parse_args()
    import json

    data = json.loads(args.script.read_text(encoding="utf-8"))
    narration = data.get("narration", "")
    path = synthesize(
        narration, args.output, voice=args.voice, speed=args.speed,
        pitch=args.pitch, amplitude=args.amplitude,
    )
    print(f"Created free local TTS draft: {path}")
    print("NOTICE: robotic system voice; not a clone or approved brand voice.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
