# Review one cut locally

Use this when choosing a score, comparing it with the unscored performance, or finding a music level. Supply a short locked picture, voice and effects without music, and one to three **music-only** stereo stems. Render each input from picture zero through the final frame, with rests, fades, EQ and intended music level already in place. Use PCM WAVs with headroom. Never pass a finished mix as a music stem.

Run this from the skill folder with paths to the project files.

```sh
python3 scripts/compare.py cut.mp4 --base voice-fx.wav \
  --music 'A=music-a.wav' --music 'B=music-b.wav' \
  --cue '0=Opening' --cue '8.25=Reveal' --cue '15.4=Response' \
  --title 'Score review' --out Compare.html
```

- Requires Python 3, ffprobe and ffmpeg with libx264 and FLAC. Use a different output path for each revision. Omit `--base` only when the cut’s first audio stream is already clean of music. The tool checks alignment by duration and timestamps with 25 ms tolerance for padding. Listen for sync and check stem identity separately.
- Cue starts are elapsed seconds in ascending order. Pick useful passages that keep setup and payoff together. Omit cues for one full-length loop. Build a separate page for each cut or pace.
- Open the HTML locally in a modern browser. Choose a score or drag its slider. **Music only** isolates it. **Voice + FX** removes all music. Each slider ranges from mute to +12 dB. **Reset** restores 0 dB. The page remembers levels for this set of recordings when local storage works. Use Reset before a matched comparison.
- The page embeds a reduced H.264 preview and 48 kHz stereo FLAC audio. It decodes all stems in memory. For long edits, compare representative excerpts with identical in/out points. The preview rounds loud peaks for safety. Browser latency and seeking can shift perceived timing. Verify frame-critical choices and levels against the actual encoded export.
- Test a cue jump, loop, music solo, mute, score switches and clear dialogue. Record the chosen stem and dB change, apply it to the music in the source mix, then render and check the master separately. Browser controls affect only the preview. The HTML contains the footage and isolated tracks, so keep it local unless sharing is authorized.
