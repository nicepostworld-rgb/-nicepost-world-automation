# Pipeline readiness

## Implemented
- NICEPOST WORLD project configuration and Shorts-only scope across six channels.
- Distribution routing: Metricool for YouTube Shorts, Instagram Reels, and TikTok; Buffer for Facebook Page, Threads, and X.
- Live Buffer channel inspection confirms X, Threads, and Facebook Page are connected and not disconnected.
- Deterministic script quality gate with URL and input validation.
- Script JSON command-line validator.
- SRT subtitle draft generator with estimated timing.
- Basic 1080x1920 FFmpeg/Pillow video draft renderer.
- Technical media gate checking video dimensions, duration, embedded audio, SRT structure, and required logo-file presence.
- Unified release gate combining script and media checks.
- GitHub Actions workflow for unit tests and Python syntax checks.
- Configuration tests covering the six-channel publishing map.

## Not completed
- Automated live topic research and source verification (first sourced research brief and English Short draft added; research automation itself is not yet implemented).
- Voice synthesis in the approved deep, warm male documentary style; Descript project discovery found no existing NICEPOST WORLD project, and no generation has been started.
- Verification that generated voice matches the user's reference sample.
- Original logo compositing into the video. The user has now supplied the standalone original NICEPOST.WORLD logo as a WEBP image in this conversation. It has not yet been converted/committed into the repository or tested in a render; the gate still checks file presence, not authenticity or visibility.
- Subtitle burn-in and synchronization against actual spoken audio.
- Full visual storytelling, motion graphics, or licensed footage.
- Reliable public media hosting or linked cloud storage.
- Working end-to-end media upload and publishing confirmation on all six channels.
- Automated platform-specific post creation and synchronized scheduling.
- Analytics ingestion, reporting, and optimization.
- Always-on external runner.

## Latest content work\n- Added `content/ideas/001-octopus-distributed-nervous-system.md`, a research brief grounded in OIST and University of Chicago sources.\n- Added `content/scripts/001-octopus-distributed-nervous-system-draft.json`, a fact-checked English narration draft. It remains `approved_for_production: false`; no production or publishing action is authorized by this draft.\n\n## Release policy
A passing technical release gate means only that required files and deterministic
technical conditions are present. It returns READY_FOR_HUMAN_FINAL_REVIEW; it
does not authorize unattended publication or prove factual, editorial, voice,
logo, or synchronization quality.

No rejected pilot, silent preview, placeholder, or unverified script may be
published. Never claim a post was scheduled or published without a platform
confirmation.

## Operational prerequisites
1. Transfer the newly supplied original WEBP logo unchanged into `assets/nicepost-world-logo.webp` and verify it in a rendered sample.
2. Establish a no-cost voice generation route that supports the approved voice direction, or request explicit approval before any paid service.
3. Render and review one complete non-published sample, including voice, captions, and logo.
4. Establish supported media hosting and verify the upload path.
5. Verify video upload and post requirements for each of the six connected channels.
6. Only then enable synchronized scheduling and analytics.

See [RELEASE_GATE.md](RELEASE_GATE.md) for the command and detailed requirements.
