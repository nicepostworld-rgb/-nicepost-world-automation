# Pipeline readiness

## Implemented
- NICEPOST WORLD project configuration and Shorts-only scope.
- Deterministic script quality gate with URL and input validation.
- Script JSON command-line validator.
- SRT subtitle draft generator with estimated timing.
- Basic 1080x1920 FFmpeg/Pillow video draft renderer.
- Technical media gate checking video dimensions, duration, embedded audio, SRT structure, and required logo-file presence.
- Unified release gate combining script and media checks.
- GitHub Actions workflow for unit tests and Python syntax checks.

## Not completed
- Automated live topic research and source verification.
- Voice synthesis in the approved deep, warm male documentary style.
- Verification that generated voice matches the user's reference sample.
- Original logo compositing into the video. The gate checks that a logo file exists, not that it is authentic or visible in the render.
- Subtitle burn-in and synchronization against actual spoken audio.
- Full visual storytelling, motion graphics, or licensed footage.
- Reliable public media hosting or linked cloud storage.
- Synchronized Metricool scheduling and confirmed publishing.
- Analytics ingestion, reporting, and optimization.
- Always-on external runner.

## Release policy
A passing technical release gate means only that required files and deterministic
technical conditions are present. It returns READY_FOR_HUMAN_FINAL_REVIEW; it
does not authorize unattended publication or prove factual, editorial, voice,
logo, or synchronization quality.

No rejected pilot, silent preview, placeholder, or unverified script may be
published. Never claim a post was scheduled or published without a platform
confirmation.

## Operational prerequisites
1. Add the original logo asset unchanged to `assets/nicepost-world-logo.webp`.
2. Establish a no-cost voice generation route that supports the approved voice direction, or request explicit approval before any paid service.
3. Render and review one complete non-published sample, including voice, captions, and logo.
4. Establish supported media hosting and verify the upload path.
5. Verify each platform's publishing permissions and required metadata in Metricool.
6. Only then enable synchronized scheduling and analytics.

See [RELEASE_GATE.md](RELEASE_GATE.md) for the command and detailed requirements.
