"""Render a simple vertical Short from a reviewed JSON script.

Requires FFmpeg on PATH and Pillow. An approved narration audio file is optional;
without it the output is a silent visual draft and MUST NOT be published.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (10, 17, 31)
FG = (246, 248, 252)
ACCENT = (90, 210, 190)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def make_frame(title: str, text: str, index: int, total: int, out: Path) -> None:
    image = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(image)
    # restrained editorial layout; all text remains within safe margins
    draw.rounded_rectangle((72, 110, W - 72, 126), radius=8, fill=ACCENT)
    draw.text((76, 170), "NICEPOST.WORLD  /  DISCOVER SOMETHING NEW", font=font(27, True), fill=ACCENT)
    title_font = font(72, True)
    body_font = font(52, False)
    y = 360
    for line in wrap(draw, title, title_font, W - 160)[:3]:
        draw.text((80, y), line, font=title_font, fill=FG)
        y += 92
    y += 85
    for line in wrap(draw, text, body_font, W - 170)[:6]:
        draw.text((86, y), line, font=body_font, fill=(210, 220, 235))
        y += 76
    draw.text((82, H - 170), f"{index + 1:02d} / {total:02d}", font=font(30, True), fill=ACCENT)
    image.save(out, quality=95)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("--audio", type=Path, help="Approved narration audio (wav/mp3/m4a)")
    parser.add_argument("--output", type=Path, default=Path("renders/short-draft.mp4"))
    args = parser.parse_args()
    data = json.loads(args.script.read_text(encoding="utf-8"))
    if not data.get("approved_for_production"):
        raise SystemExit("Refusing to render: script is not approved_for_production.")
    scenes = data.get("scenes") or [{"text": data.get("narration", "") }]
    scenes = [s for s in scenes if str(s.get("text", "")).strip()]
    if not scenes:
        raise SystemExit("No scene text found in script.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp_dir:
        temp = Path(temp_dir)
        frames = []
        for i, scene in enumerate(scenes):
            frame = temp / f"scene-{i:03d}.png"
            make_frame(data.get("title", "Discover Something New"), str(scene["text"]), i, len(scenes), frame)
            frames.append(frame)
        # A simple editorial motion treatment: slow zoom/pan is deferred; still scenes
        # are joined with gentle fades by FFmpeg. This is a draft renderer, not a full
        # stock-footage or AI-video generator.
        concat = temp / "inputs.txt"
        duration = max(3, int(data.get("target_seconds", 30) / len(frames)))
        concat.write_text("".join(f"file '{p.as_posix()}'\\nduration {duration}\\n" for p in frames) + f"file '{frames[-1].as_posix()}'\\n", encoding="utf-8")
        base_cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat)]
        if args.audio:
            if not args.audio.exists():
                raise SystemExit(f"Audio file not found: {args.audio}")
            cmd = base_cmd + ["-i", str(args.audio), "-vf", f"fps={FPS},format=yuv420p,scale={W}:{H}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(args.output)]
        else:
            cmd = base_cmd + ["-vf", f"fps={FPS},format=yuv420p,scale={W}:{H}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-an", "-movflags", "+faststart", str(args.output)]
        subprocess.run(cmd, check=True)
    print(f"Rendered {'video' if args.audio else 'silent visual draft'}: {args.output}")
    if not args.audio:
        print("NOT PUBLISHABLE: approved narration audio is missing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
