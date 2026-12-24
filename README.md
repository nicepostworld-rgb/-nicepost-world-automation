# NICEPOST WORLD — Shorts Automation

**Brand promise:** Discover Something New Every Day.

This repository is the working foundation for the NICEPOST WORLD short-form content pipeline. The target distribution footprint is six connected channels:
- YouTube Shorts, Instagram Reels, and TikTok via Metricool.
- Facebook Page/Reels, Threads, and X via Buffer.

The intended workflow is one approved master Short with platform-appropriate derivatives. The same vertical video is intended for YouTube Shorts, Instagram Reels, TikTok, and Facebook Reels. X and Threads receive a suitable post derived from the same episode (video where supported, otherwise a concise text/thread adaptation). Actual publishing support and media requirements must be verified per connected channel before scheduling.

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

## Publishing routes
| Platform | Connected publisher | Intended format |
|---|---|---|
| YouTube | Metricool | YouTube Short |
| Instagram | Metricool | Reel |
| TikTok | Metricool | Short video |
| Facebook Page | Buffer | Reel/video post |
| Threads | Buffer | Video post when accepted; otherwise text/thread derivative |
| X | Buffer | Video post when accepted; otherwise text/thread derivative |

Connected account status is not the same as a successful media upload or a confirmed post. The publishing adapter must check asset readiness, platform-specific metadata, and final post status. Never report a post as scheduled or published without the platform's confirmation.

## Current status
The repository now runs a scheduled discovery-and-draft workflow: it collects candidate topics from public RSS feeds, labels them unverified, creates research briefs and blocked editorial outlines, and runs unit tests. It does **not** yet fact-check primary sources, approve scripts, produce brand-approved narration, render release-ready videos, or publish to social platforms. The daily workflow is scheduled for 09:15 WIB; a scheduled configuration is not proof that a run succeeded.

The current automation is intentionally fail-closed. Unverified research drafts are not production assets, and no post is published by the GitHub Actions workflow.

## Planned pipeline
1. Research and source verification
2. English Shorts script and fact-check
3. Voiceover generation using the approved voice direction
4. Vertical video assembly, captions, and unchanged logo watermark
5. Automated quality checks
6. Synchronized publishing across all six channels using Metricool and Buffer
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
