# Music editing and mix verification

Use the user's editor or DAW when one is established. The following local workflow is useful for short speech-led cuts. Paths in examples assume the skill directory as the working directory. Use absolute media paths when working elsewhere.

## Establish the clock and the source

Inspect streams, rate, start times, duration, layout and current loudness. Listen to what's already printed. Choose the intended program and language when there are multiple audio streams. A single stereo file may include narration, cuts, hits and music together. Label it honestly. A waveform or transcript cannot identify a clean stem.

- With separate tracks, keep speech, room tone, effects and music editable. With an unscored voice-plus-effects master, hold that track fixed across comparisons. Use the cleanest available production audio for the final sum.
- Listen for musical events in the scene itself. A crowd chant, a musician on camera or a mechanical pulse may already carry the emotional turn. Give it space. If a cue overlaps it, check the harmony and rhythmic relationship.
- With inseparable music, seek the matching unscored export or project stems locally. If unavailable, explain the limitation. Work on spotting or an isolated cue while waiting for the needed asset. Avoid stacked scores, phase subtraction presented as clean isolation, and promises that lowering the whole mix protects the voice.
- Preserve the cut unless a timing change is requested. For alternate speeds, process dialogue with pitch preservation, review consonants and laughter, then verify the new picture landmarks before fitting music. Keep a separate timeline for each version. Variable frame rates need presentation timestamps. Confirm any offset between timeline zero, first picture and audio start.

## Fit phrases to picture

Pick the audible event that corresponds to each hard sync point. A pickup can begin well before the graphic. The target could be the attack, the widest point of the swell, a harmonic turn, or the end of a decay. State the choice and any deliberate lead or lag.

For a constant frame rate use the exact rational rate and zero-based frame numbers. At 30 fps, frames 156 to 244 span 88/30 = 2.93333 seconds. A recorded phrase between attacks at 5.255 and 8.475 seconds spans 3.220 seconds. The pitch-preserving **playback speed factor** is 3.220 ÷ 2.93333 = 1.09773. Some tools instead want the reciprocal as the **duration ratio**. Apply the adjustment to that phrase only. Work in sample indices for the final alignment. At 48 kHz, the 88-frame span is 140,800 samples.

1. Mark source in/out, source landmark, destination landmark, rate and handles. For a uniform speed factor, nominal clip start = destination landmark − (source landmark − source in) / speed. Re-locate the attack after stretching. Transient detectors and waveform correlation can help verify it. A perceived arrival may precede the loudest sample.
2. Let the strongest phrase play naturally when the intervening images can tolerate it. For two firm endpoints, fit the interior or edit at rests. If a stretch smears percussion or produces metallic tails, use another phrase, preserve more of the original attack or relax a soft hit.
3. At a splice, listen for changes in key, rhythmic phase, orchestral size, room tone and stereo image. Keep a coherent take when a spectacular second take sounds pasted on. Place any necessary fade before the attack or inside a quiet tail. Check at normal speed with picture.
4. Preserve chosen silence in a full-length music-only file from sample zero. Rests belong to the score. Keep breaths, production effects and natural room decay where they help the line.

## Mix in context

Start from the unchanged spoken performance. Bring up the chosen passage until its function is audible. Test the hardest noun, quietest phrase and densest overlapping sounds at low playback level. When two elements compete, choose which deserves the foreground.

- Move or thin a musical answer that masks the line. Use small local gain rides around key syllables and production effects, recovering between ideas. Listen for pumping before applying broad ducking.
- Find the interfering frequency or register by listening. In a stereo score, a light EQ dip in the mid component of a mid/side pair can preserve the sides around speech. Check the mono fold afterward. Remove rumble only where present. Avoid habitual midrange scoops or fixed ducking amounts.
- When comparing options, preserve the same spoken track and pace. Check perceived prominence and integrated level. A 0.5 LU difference can be a useful comparison tolerance. A sparse snare and sustained strings can meter alike while sounding very different. Judge the balance in context and in solo.
- Use a delivery specification when provided. Otherwise keep the voice near the accepted source presentation and leave conservative true-peak headroom through encoding. Around −1 to −2 dBTP can be a starting point for a compressed preview. Around −14 LUFS is a common target for social video. Treat it as a target rather than a rule. Listen for damage before enforcing a number.

## Export without surprises

Keep high-quality source files and rendered music separate. Save a placement record or cue sheet with the source and destination landmarks, adjustments, gain rides, deliberate omissions, provenance and uncertainties. For generated material record the tool, brief and selected take locally. Keep private generation state and signed links out of deliverables. For supplied recordings, distinguish local review permission from clearance for distribution.

If the existing picture is MP4-compatible and the **finished stereo mix** exactly matches its timeline, this example replaces audio without recompressing video. Confirm stream selection and timing first. It produces a new single-program review MP4. Preserve additional streams separately if required.

```sh
ffmpeg -n -v error -i locked.mp4 -i finished-mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 288k -ar 48000 -movflags +faststart scored.mp4
```

A music-only stem is not a finished mix. Avoid truncating the picture to the music length. Preview controls change playback locally. To commit an adjustment, use the matching aligned stem at its original trim plus the requested dB delta, rebuild from the unchanged base, then recheck encoded peaks. If a listening copy was boosted 7 dB and the desired fader adjustment is +3 dB relative to the original mix, apply −4 dB to that copy. Prevent double application.

## Verify the actual deliverable

The optional [check_mix.py](../scripts/check_mix.py) runs locally using Python 3, NumPy, FFmpeg and FFprobe. It measures the first program audio in each named file and prints JSON. Use a same-speed base and aligned music. Omit optional files or windows when unavailable. Choose real windows from this cut.

```sh
python3 scripts/check_mix.py scored.mp4 --base voice-fx.wav --music music-in-mix.wav \
  --window 17.27:19 --window 21:23 --window 23.14:23.44
```

- Window boundaries use seconds from zero. RMS uses decoded stereo at 48 kHz. A positive or negative `--music-gain-db` applies only to music window readings. Full-file loudness and peak readings always describe the input as stored.
- `-inf` in a window indicates digital silence. A null level or short sample count can indicate missing coverage. Check for tails and encoder padding. A silent music window with audible dialogue is often exactly right.
- `mix_mono_delta_db` compares average stereo power with the arithmetic mono fold in that window. Inspect unexpected loss by ear. A low average loss can hide cancellation in a single cue.
- The alignment check estimates common signal lag near the beginning, middle and end within ±125 ms. A positive result means the mix trails the base. Quiet windows or weak correlation return no estimate. Repeating music can give false matches. Check stream start times separately, verify important events against the picture, and inspect more windows if drift is suspected. Zero reported lag in samples tested does not certify every frame.

Listen through the entire encoded delivery at normal speed using audio-capable tools. Review the solo score, mono, low-level words, fades, speed edits and ending. Label a filtered small-speaker simulation as such. Verify the file decodes, image dimensions, frame count, intended timing, channel layout, integrated loudness and true peak. If stream copying, compare the encoded picture streams when practical. Test the local player offline if supplied. For a salient flaw, revise and listen again. If listening is unavailable, distinguish measured facts from the outstanding listening test.
