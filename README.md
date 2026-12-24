# NICEPOST WORLD — Shorts Automation

**Brand promise:** Discover Something New Every Day.

This repository is the working foundation for the NICEPOST WORLD short-form video pipeline. The initial scope is **YouTube Shorts, Instagram Reels, and TikTok**, with the same approved video and caption published across connected platforms.

## Content pillars
1. Data & interesting facts
2. Technology & AI
3. Science & knowledge
4. World & global trends

## Production requirements
- Audience: US, UK, Canada, Australia, and New Zealand.
- Published content and narration: English.
- Editorial conversation and project coordination: Indonesian.
- Format: vertical 9:16 Shorts.
- Voice direction: deep, warm, resonant male documentary narration; calm, natural, authoritative; target pace 0.95×.
- Use the supplied NICEPOST WORLD logo asset unchanged as a watermark when it is made available to the production runner.
- Do not publish the earlier pilot video. It was rejected and is not approved for publication.

## Current status
This is a starter repository, not a running publishing system yet. No video-generation provider, voice provider, public media storage, or publishing credentials are configured here. GitHub Actions can validate project files; it cannot by itself generate finished videos or publish to social platforms.

## Planned pipeline
1. Research and source verification
2. English Shorts script and fact-check
3. Voiceover generation using the approved voice direction
4. Vertical video assembly, captions, and unchanged logo watermark
5. Automated quality checks
6. Synchronized publishing to connected platforms
7. Performance reporting and timing optimization

## Safety and publishing rules
- Never publish a draft or asset that fails factual, audio, visual, or format checks.
- Never publish the rejected pilot.
- Keep API keys and platform tokens in GitHub Actions Secrets or a secure external secret store. Never commit credentials.
- Do not purchase subscriptions or incur paid API usage without explicit approval.
- Do not claim unattended or 24/7 operation until an external runner and all required integrations are configured and tested.

## Repository layout
- `config/project.json`: project settings and production constraints.
- `content/ideas/`: researched topic briefs.
- `content/scripts/`: approved English scripts and source notes.
- `assets/`: non-secret brand assets (add the original logo here when available).
- `src/`: automation code.
- `tests/`: automated checks.

## Local validation
Run:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs these checks on pushes and pull requests.
