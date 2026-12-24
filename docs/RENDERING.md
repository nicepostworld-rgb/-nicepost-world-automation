# Rendering a NICEPOST WORLD Short

The renderer creates a 1080x1920 H.264 MP4 from an approved JSON script using Pillow and FFmpeg. It creates typography-led scenes; it is not AI footage or a full motion-graphics/bar-chart race.

## Requirements
- Python 3.10+
- FFmpeg available on PATH, built with the subtitles/libass filter
- Pillow: `pip install -r requirements.txt`

## Script structure
Use `content/scripts/script-template.json` as a starting point. Add a `scenes` array, for example:

```json
"scenes": [
  {"text": "A surprising opening fact."},
  {"text": "The evidence behind the fact."},
  {"text": "Why it matters."}
]
```

Only scripts with `approved_for_production: true` can render. Factual claims must be verified and source URLs supplied; automated checks validate metadata, not truth.

## Create a subtitle draft

```bash
python -m src.shorts_pipeline.subtitles content/scripts/approved-script.json --duration 27.4 --output renders/captions.srt
```

Timing is estimated from word count. Review and synchronize the SRT against the final narration before rendering.

## Render a narrated video with watermark and burned-in captions

```bash
python -m src.shorts_pipeline.render_short content/scripts/approved-script.json \
  --audio path/to/approved-narration.wav \
  --captions renders/captions.srt \
  --logo assets/nicepost-world-logo.webp \
  --output renders/short.mp4
```

The original logo image is composited as a watermark; its artwork is not recreated. The renderer refuses a narrated render if the audio, logo, or reviewed SRT is missing. Use the exact original user-provided logo asset at the configured path.

For internal visual previews only, `--silent-draft` permits rendering without audio. Such output is explicitly not publishable. The renderer does not synthesize speech, clone a voice, fetch stock footage, or upload/publish media.
