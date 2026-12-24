"""Render a vertical Short draft from a reviewed JSON script.

Requires FFmpeg and Pillow. Publishable output requires an approved narration
audio file; silent drafts require the explicit --silent-draft flag.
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
    parser.add_argument("--logo", type=Path, help="Original NICEPOST WORLD logo image; required for publishable renders")
    parser.add_argument("--captions", type=Path, help="Reviewed SRT captions; required for publishable renders")
    parser.add_argument("--silent-draft", action="store_true", help="Explicitly allow a non-publishable silent draft")
    parser.add_argument("--output", type=Path, default=Path("renders/short-draft.mp4"))
    args = parser.parse_args()
    data = json.loads(args.script.read_text(encoding="utf-8"))
    if data.get("approved_for_production") is not True:
        raise SystemExit("Refusing to render: script is not approved_for_production.")
    if args.audio and not args.audio.is_file():
        raise SystemExit(f"Audio file not found: {args.audio}")
    if not args.audio and not args.silent_draft:
        raise SystemExit("Approved narration audio is required. Use --silent-draft only for internal previews.")
    if args.audio and (not args.logo or not args.logo.is_file()):
        raise SystemExit("Original logo image is required for a narrated render.")
    if args.audio and (not args.captions or not args.captions.is_file()):
        raise SystemExit("Reviewed SRT captions are required for a narrated render.")

    scenes = data.get("scenes") or [{"text": data.get("narration", "")}]
    scenes = [s for s in scenes if isinstance(s, dict) and str(s.get("text", "")).strip()]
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
        concat = temp / "inputs.txt"
        duration = max(3, int(data.get("target_seconds", 30) / len(frames)))
        concat.write_text("".join(f"file '{p.as_posix()}'\nduration {duration}\n" for p in frames) + f"file '{frames[-1].as_posix()}'\n", encoding="utf-8")
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat)]
        if args.audio:
            cmd += ["-i", str(args.audio), "-i", str(args.logo)]
            subtitle_path = str(args.captions.resolve()).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
            cmd += ["-filter_complex", f"[0:v]fps={FPS},scale={W}:{H},subtitles='{subtitle_path}'[base];[2:v]scale=220:-1[watermark];[base][watermark]overlay=W-w-64:H-h-100,format=yuv420p[vout]", "-map", "[vout]", "-map", "1:a:0"]
        else:
            cmd += ["-vf", f"fps={FPS},format=yuv420p,scale={W}:{H}"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-movflags", "+faststart"]
        if args.audio:
            cmd += ["-c:a", "aac", "-shortest"]
        else:
            cmd += ["-an"]
        cmd.append(str(args.output))
        subprocess.run(cmd, check=True)
    print(f"Rendered {'narrated video draft' if args.audio else 'silent internal preview'}: {args.output}")
    if not args.audio:
        print("NOT PUBLISHABLE: narration audio is missing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
