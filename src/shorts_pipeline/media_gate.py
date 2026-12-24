"""Pre-publication checks for the actual rendered media assets.

This gate checks file presence and technical metadata. It cannot judge whether
the narration sounds right, the logo is the approved original, or claims are true.
Those require separate editorial review.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


def _probe(path: Path) -> dict[str, Any]:
    executable = shutil.which("ffprobe")
    if not executable:
        raise RuntimeError("ffprobe is required to inspect rendered video.")
    result = subprocess.run(
        [
            executable, "-v", "error", "-show_streams", "-show_format",
            "-of", "json", str(path),
        ],
        check=True, capture_output=True, text=True,
    )
    return json.loads(result.stdout)


def validate_media(
    video_path: str | Path,
    audio_path: str | Path,
    subtitle_path: str | Path,
    logo_path: str | Path,
    *,
    require_logo: bool = True,
    min_duration: float = 15,
    max_duration: float = 60,
) -> dict[str, Any]:
    video = Path(video_path)
    audio = Path(audio_path)
    subtitles = Path(subtitle_path)
    logo = Path(logo_path)
    errors: list[str] = []

    for label, path in (
        ("Video", video), ("Narration audio", audio),
        ("Subtitle file", subtitles),
    ):
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"{label} file is missing or empty: {path}")

    if require_logo and (not logo.is_file() or logo.stat().st_size == 0):
        errors.append(f"Original logo asset is missing or empty: {logo}")

    metadata: dict[str, Any] = {}
    video_duration = 0.0
    source_audio_duration = 0.0
    if video.is_file() and video.stat().st_size:
        try:
            metadata = _probe(video)
            streams = metadata.get("streams", [])
            video_streams = [s for s in streams if s.get("codec_type") == "video"]
            audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
            if not video_streams:
                errors.append("Rendered file has no video stream.")
            else:
                stream = video_streams[0]
                if stream.get("width") != 1080 or stream.get("height") != 1920:
                    errors.append("Video dimensions must be 1080x1920 (9:16).")
                duration = float(metadata.get("format", {}).get("duration", stream.get("duration", 0)) or 0)
                video_duration = duration
                if not min_duration <= duration <= max_duration:
                    errors.append(f"Video duration must be between {min_duration} and {max_duration} seconds.")
            if not audio_streams:
                errors.append("Rendered video has no embedded narration audio.")
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError, RuntimeError) as exc:
            errors.append(f"Could not inspect rendered video: {exc}")

    if audio.is_file() and audio.stat().st_size:
        try:
            audio_metadata = _probe(audio)
            audio_streams = [s for s in audio_metadata.get("streams", []) if s.get("codec_type") == "audio"]
            if not audio_streams:
                errors.append("Narration source file has no audio stream.")
            else:
                audio_duration = float(audio_metadata.get("format", {}).get("duration", audio_streams[0].get("duration", 0)) or 0)
                source_audio_duration = audio_duration
                if audio_duration <= 0:
                    errors.append("Narration source file has no measurable duration.")
                elif video_duration and abs(video_duration - audio_duration) > 1.5:
                    errors.append("Narration audio and rendered video durations differ by more than 1.5 seconds.")
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError, RuntimeError) as exc:
            errors.append(f"Could not inspect narration source file: {exc}")

    if subtitles.is_file() and subtitles.stat().st_size:
        try:
            srt = subtitles.read_text(encoding="utf-8-sig")
            if "-->" not in srt or not any(line.strip().isdigit() for line in srt.splitlines()):
                errors.append("Subtitle file does not look like a numbered SRT.")
            else:
                import re
                times = re.findall(r"(\\d{2}):(\\d{2}):(\\d{2}),(\\d{3})\\s+-->\\s+(\\d{2}):(\\d{2}):(\\d{2}),(\\d{3})", srt)
                if not times:
                    errors.append("Subtitle file has no parseable SRT time ranges.")
                elif video_duration:
                    last = times[-1]
                    end_seconds = int(last[4]) * 3600 + int(last[5]) * 60 + int(last[6]) + int(last[7]) / 1000
                    if end_seconds > video_duration + 0.25:
                        errors.append("Subtitle cues extend beyond the rendered video duration.")
        except UnicodeError:
            errors.append("Subtitle file must be UTF-8 encoded.")

    return {
        "passed": not errors,
        "errors": errors,
        "metadata": metadata,
        "checks": {
            "video": str(video),
            "audio": str(audio),
            "subtitles": str(subtitles),
            "logo": str(logo),
            "logo_required": require_logo,
            "video_duration_seconds": video_duration,
            "source_audio_duration_seconds": source_audio_duration,
        },
    }
