# Pipeline readiness

## Implemented
- NICEPOST WORLD project configuration and Shorts-only scope across six channels.
- Distribution routing: Metricool for YouTube Shorts, Instagram Reels, and TikTok; Buffer for Facebook Page, Threads, and X.
- Live Buffer channel inspection confirms X, Threads, and Facebook Page are connected and not disconnected.
- Deterministic script quality gate with URL and input validation.
- Script JSON command-line validator.
- SRT subtitle draft generator with estimated timing.
- Basic 1080x1920 FFmpeg/Pillow video draft renderer.
- Technical media gate checking video dimensions, duration, embedded audio, SRT structure, required logo-file presence, and audio/video duration alignment.
- Unified release gate combining script and media checks.
- GitHub Actions workflow for unit tests and Python syntax checks.
- Configuration tests covering the six-channel publishing map.
- Original NICEPOST.WORLD logo supplied by the user as a WEBP image in this conversation. The exact asset is the approved brand identity; it must not be redrawn, cropped, recolored, or substituted.

## Not completed
- Automated live topic discovery from five public RSS feeds; feed results are explicitly unverified.
- Structured research briefs and editorial script-outline drafts generated from RSS candidates; they remain blocked from production and contain no auto-verified claims.
- Automated primary-source fact verification and finished AI-assisted narration writing are not implemented.
- Free local eSpeak NG draft voiceover module and unit tests added. It has not yet been executed in a runner; its voice is robotic and is not approved as the final brand narration.
- Verification that generated voice matches the user's reference sample.
- Transfer of the original WEBP logo into the repository and verification in a rendered sample.
- Subtitle burn-in and synchronization against actual spoken audio.
- Full visual storytelling, motion graphics, or verified licensed/free footage.
- Reliable public media hosting or linked cloud storage.
- Working end-to-end media upload and publishing confirmation on all six channels.
- Automated platform-specific post creation and synchronized scheduling.
- Analytics ingestion, reporting, and optimization.
- Always-on external runner and end-to-end operational monitoring.

## Free-only operating policy
- Use only tools, services, and usage allowances that are verifiably free.
- Do not start paid subscriptions, paid APIs, paid generation, or consume limited paid-service quotas without the user's explicit approval.
- Prefer open-source local tools and free GitHub Actions capacity available to this public repository.
- Do not assume a connected account's free tier includes API access, media hosting, generation credits, or automated publishing.
- If a required free capability cannot be verified, stop that stage, record the blocker, and do not silently fall back to a paid service.
- Keep publishing disabled until a complete asset passes factual, editorial, audio, caption, logo, technical, and platform-specific checks.
- Never claim a post was scheduled or published without confirmation from the destination platform.

## Free voiceover implementation
- Added `src/shorts_pipeline/free_voiceover.py`, a local eSpeak NG wrapper with configurable English voice, speed, pitch, and amplitude.
- Added unit tests in `tests/test_free_voiceover.py` and usage notes in `docs/FREE_VOICEOVER.md`.
- This is a free, local, robotic TTS fallback. It does not clone the user's reference voice and has not yet been run or quality-approved. No paid generation or limited HeyGen quota was used.

## Latest content work
- Added `content/ideas/001-octopus-distributed-nervous-system.md`, a research brief grounded in OIST and University of Chicago sources.
- Added `content/scripts/001-octopus-distributed-nervous-system-draft.json`, a fact-checked English narration draft. It remains `approved_for_production: false`; no production or publishing action is authorized by this draft.

## Release policy
A passing technical release gate means only that required files and deterministic technical conditions are present. It returns READY_FOR_HUMAN_FINAL_REVIEW; it does not authorize unattended publication or prove factual, editorial, voice, logo, or synchronization quality.

No rejected pilot, silent preview, placeholder, or unverified script may be published.

## Operational prerequisites
1. Transfer the exact user-supplied original WEBP logo unchanged into `assets/nicepost-world-logo.webp` and verify it in a rendered sample.
2. Establish a genuinely free voice generation route with acceptable quality, or leave voice generation blocked.
3. Render and review one complete non-published sample, including voice, captions, and logo.
4. Establish supported free media hosting and verify the upload path.
5. Verify video upload and post requirements for each of the six connected channels using free access only.
6. Confirm free automation/API access for each publishing destination.
7. Only then enable synchronized scheduling and analytics.

See [RELEASE_GATE.md](RELEASE_GATE.md) for the command and detailed requirements.
