# Free local voiceover draft

NICEPOST WORLD can create a no-cost English WAV draft locally with eSpeak NG.
It is open-source system text-to-speech and does not call a paid API, use
HeyGen credits, or clone the supplied voice sample.

**Quality limitation:** eSpeak NG sounds synthetic/robotic. The default
`en-us+m3` voice with a slower rate and lower pitch is only a technical
fallback for pipeline testing. It is not represented as a natural documentary
voice or as a match for the user's reference voice. Do not publish it unless
the user explicitly accepts this voice quality.

## Install

Ubuntu/Debian:

```bash
sudo apt-get update
sudo apt-get install -y espeak-ng
python -m pip install -r requirements.txt
```

## Generate a draft

```bash
python -m src.shorts_pipeline.free_voiceover content/scripts/001-octopus-distributed-nervous-system-draft.json --output renders/octopus-voice-draft.wav
```

Tune `--speed` (80–300 words/minute), `--pitch` (0–99), and
`--amplitude` (0–200) after listening. The default speed is 145 and pitch is
35. The script must still pass editorial approval separately; voice generation
does not approve a script or authorize publication.

## Next production step

Listen to the generated WAV, then create and manually synchronize SRT captions
against that actual audio. The current subtitle generator estimates timing from
word count and is not a substitute for synchronization. Use the existing
renderer only after the script is approved, the original logo file is present,
and captions have been reviewed. The release gate must remain fail-closed.


## Run it on the free public-repository runner

1. Open the repository's **Actions** tab.
2. Select **Free voiceover draft**.
3. Choose **Run workflow** on the `main` branch.
4. Keep the default script path and speed for the first test.
5. When it finishes, download the `nicepost-free-voiceover-draft` artifact and listen to the WAV.

This workflow is manual by design: it creates only a seven-day test artifact, does not publish, does not use API keys, and does not consume HeyGen or paid-generation credits. The run itself has not yet been triggered or verified from this assistant session.
