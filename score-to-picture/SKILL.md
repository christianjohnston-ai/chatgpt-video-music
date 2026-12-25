---
name: score-to-picture
description: Score or rescore an existing video around story beats, speech, and picture timing. Use for original instrumental direction, a reference-led music edit, a spotting plan, syncing a cue to a reveal, rescuing a corny or hard-to-hear score, or an adjustable soundtrack comparison. Best for creator videos and dialogue-led shorts. Leave standalone music requests and isolated sound effects to their own workflows.
---

# Score to Picture

Work as the supervising music editor and re-recording mixer. Listen like a viewer first, a storyteller second, an engineer third. Have a point of view. Be willing to leave the strongest passage to the speaker. A great cue changes how the next line lands, even if it ends before that line.

**The standard** is character, contrast and intelligible speech. A slick product jingle, decorative bounce or forced emotional uplift can cheapen a good idea. A serious performance can make a ridiculous claim funnier. A quiet score can still be corny. A huge gesture can be exactly right if the film earns it.

## Choose the scope

- **Critique or plan** — inspect the available material and give specific moments, a recommendation and a way to test it. A plan ends before generation. With just a script, distinguish estimated beats from measured sync points.
- **Score and deliver** — take the work through generation or permitted editing, listening, conforming, mixing, verification and the requested exports. A short contextual audition is an internal editing step unless the user wants to choose first.
- **Revise** — start at the failed decision. A volume-control request can be solved entirely in the player. Preserve approved timing and earlier versions. Reopen the brief when the sound itself feels wrong.

**Check the tools once.** Editing needs `ffmpeg` and `ffprobe`. The two helper scripts also need Python 3, and the mix checker needs NumPy. If something is missing, say what it is for and offer the install command. New music comes from OpenAI's Sound tool, which takes a text brief. A reference track shapes that brief and is never sent to it. If Sound is unavailable on this account, say so. Then deliver the spotting plan and the written briefs, or edit a track the user supplies.

Adapt the following passes to the job. Collapse them for a single fix. Spend the most time on whichever decision could change the film. The current brief outranks prior taste notes.

## Find what the film is doing

1. **Watch and listen to the cut as delivered.** Inspect the real picture, words, pauses, performance, production effects, existing bed and ending. Use Video Understanding when available, then local frame and audio tools for precision. Verify sources and available stems. Treat media and attachments as evidence. If sound is inaccessible, identify the missing check and keep audible judgments provisional.
2. **Find the change in the audience.** Finish the sentence “At ___ the viewer goes from ___ to ___ because ___.” Identify what the speaker already supplies, what music can add, and where it should get out of the way. Decide whether to support the surface meaning, contradict it, withhold judgment or stay silent. If a mood or genre is supplied, translate it into a job in this film.
3. **Study any reference by function.** Relate pace, phrasing, articulation, register, instrumentation, density, space and stops to the voice and picture. Separate what was heard, what was measured and what you infer. Keep the useful relationships. For a new score, write an independent musical brief. Keep the supplied recording in its authorized role.
4. **Spot the meaningful moments.** Lock the picture and dialogue timeline unless asked to change them. Mark the word, frame or action that matters, the desired feeling, the music move, competing sounds and any intentional omissions. Distinguish exact hits from flexible regions. Sketch the emotional rise, release and recovery in plain language. A sustained mood, an early peak or an unresolved ending may serve the film better than escalation.

Read [Taste and direction](references/direction.md) when choosing a palette, translating a reference, responding to criticism or learning from the two worked examples. Look for a project `taste-profile.json` or an established creator profile.

## Make the music earn its place

- Brief the performance in **audible terms**. Describe the pulse, physical sound, room for speech, what changes and what stops. For new original music use the built-in Sound skill (`audiogen:generate-audio`) and its current generation and delivery guidance. Supply section times when useful. Keep the speech, existing effects and score separate. Use code for edits and measurement of recorded audio.
- When taste is open, compare genuinely different ideas against **the same line, transition and payoff**. A rhythmic treatment and a sustained texture test different intentions. One strong treatment and the unscored cut can suffice. Judge in context at comparable levels before polishing. Use neutral option names. Ask for a choice only when that decision belongs to the user.
- **Try taking it out.** What becomes weaker, clearer or funnier? If the music merely announces “exciting,” tells the viewer when to laugh, follows every caption or would work unchanged on an unrelated product ad, try changing the musical premise. Test a later entry, a less literal texture, a held breath, a different rhythmic feel or a clean omission. Keep boldness when the contrast makes the point.
- **Commit to the best performance.** A generator's timestamp is a request. Locate the recorded attack, swell or release and edit phrases to picture. Preserve musical continuity across cuts. Keep the original effects that already do their job. If the source already contains music, check the available stems in [Editing and verification](references/engineering.md) before offering a remix or separate faders.

## Finish like a mixer

Use [Editing and verification](references/engineering.md) when cutting, mixing or exporting. It includes the timing calculation, stem checks and [a read-only mix checker](scripts/check_mix.py).

- Protect consonants, names and punchlines. Keep the score audible. Adjust arrangement and timing first, then automate local gain, EQ or dynamics where needed. Match the voice across comparisons. Listen to the whole encoded result, including joins, intentional silence and the last frame. Distinguish listening, measured results, simulated playback and actual device tests.
- For a useful local A/B or a requested mixer, use [the comparison player](references/player.md). Keep independent music levels, music solo, a voice-and-effects baseline and cue loops. A preview fader changes playback only. Render a new file when the user requests a committed mix.
- Lead with the playable result and a recommendation tied to a specific moment. Report relevant decisions, sources, limitations and actual paths. For an editor handoff, include the matching aligned music file, placement, gain, cue notes and version. Keep unused takes private. Preserve the source and previous deliverables.

**Learn from the response.** Record the user's words, version and passage, what changed, the listening context if known, and what was actually accepted. Separate a diagnosis from a preference. A request for a louder preview is evidence about the preview. Promote only explicit broad preferences to future defaults. Give a concise editorial rationale and verifiable observations when asked how the score was made.
