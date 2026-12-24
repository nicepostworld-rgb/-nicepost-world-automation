# Rendering a NICEPOST WORLD Short

The renderer creates a 1080×1920 H.264 MP4 from an approved JSON script using Pillow and FFmpeg. It is deliberately simple: typography-led scenes, not AI footage or a full bar-chart race.

## Requirements
- Python 3.10+
- FFmpeg available on PATH
- Install dependencies with `pip install -r requirements.txt`

## Script structure
Use `content/scripts/script-template.json` as a starting point. Add a `scenes` array, for example:

```json
"scenes": [
  {"text": "A surprising opening fact."},
  {"text": "The evidence behind the fact."},
  {"text": "Why it matters."}
]
```

Only scripts with `approved_for_production: true` can render. Factual claims must be marked verified and source URLs supplied; the automated checks validate metadata, not truth.

## Generate subtitle draft

```bash
python -m src.shorts_pipeline.subtitles content/scripts/approved-script.json --duration 27.4 --output renders/captions.srt
```

The timing is estimated from word count and duration. It must be checked against the final voice track.

## Render

```bash
python -m pip install -r requirements.txt
python -m src.shorts_pipeline.render_short content/scripts/approved-script.json --audio path/to/approved-narration.wav --output renders/short.mp4
```

Without `--audio`, the result is a silent visual draft and must not be published. This renderer does not synthesize speech, clone a voice, fetch stock footage, or upload/publish media. The original logo asset has not yet been added to this repository, so watermark compositing is not enabled.
