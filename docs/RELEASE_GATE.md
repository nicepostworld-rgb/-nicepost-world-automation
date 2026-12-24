# Release gate and operational readiness

## One-command release check

From the repository root:

```bash
python -m src.shorts_pipeline.release_gate content/scripts/approved-script.json \
  --video renders/final.mp4 \
  --audio renders/narration.wav \
  --subtitles renders/captions.srt \
  --logo assets/nicepost-world-logo.webp
```

Exit code 0 means the script and media passed deterministic technical checks.
Exit code 1 means release is blocked. Exit code 2 means the script file could
not be read or parsed.

A passing result means **READY_FOR_HUMAN_FINAL_REVIEW**, not automatic permission
to publish. The gate cannot verify factual truth, naturalness or suitability of
the selected voice, original-logo authenticity, subtitle synchronization, or
whether visuals accurately represent the narration.

## Required files

- Approved English script JSON with verified claims and source URLs.
- Final 1080x1920 MP4, 15–60 seconds, with embedded narration audio.
- Narration audio source file.
- UTF-8 SRT subtitle file.
- Original NICEPOST WORLD logo file, unchanged.

The renderer currently produces a visual draft and muxes a supplied audio file.
It does not synthesize the preferred voice or composite the original logo.
Do not treat its current output as final branded creative.

## Publishing boundary

Metricool scheduling requires a finished media asset available through a public
media URL or a supported linked cloud drive, plus correct network-specific
metadata and connected account permissions. Do not schedule a placeholder,
silent preview, rejected pilot, or asset that has not passed release checks.

No API credentials, paid provider, public media host, or always-on runner are
configured by this repository. Do not commit secrets. Do not incur paid usage
without explicit user approval.

## Current completion status

Implemented: project configuration, script validation, subtitle draft generator,
basic vertical renderer, technical media gate, unified release gate, and GitHub
Actions test workflow.

Not completed: source research automation, preferred-voice synthesis, logo
compositing, subtitle burn-in and timing review, full visual production, media
hosting, synchronized Metricool publishing, and analytics reporting.

No post is considered published until the platform confirms it.
