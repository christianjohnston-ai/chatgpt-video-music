# Music for your videos, made by ChatGPT

**Give ChatGPT or Codex your video and a song you like. It reverse engineers the song, breaks down what your viewer
should feel at each moment, makes original music for your video, and times it to your words and cuts.**

It works like a music editor. It decides where music helps and where silence is better, and it keeps your voice and
sound effects as they are.

You need a paid ChatGPT plan, because the music comes from OpenAI's Sound tool. Sound works on the web and in the
desktop app.

## Start here: ChatGPT, nothing to install

1. Open ChatGPT on your computer. Choose **Work** and turn on higher reasoning. Sound does not run in Instant.
2. Attach your video. Use a version with **no music in it yet**. A short one, under a minute, is best for the first try.
   If there is a song you like, attach that too.
3. Copy the text in this box (the copy icon is at its top right), paste it in and send.

```text
Score the video I attached.
Act as its music editor and
sound mixer. Make original
instrumental music with Sound,
then give me the finished
video.

If I also attached a song I
like, reverse engineer it
first: speed, instruments, how
it builds, where it stops, and
why that works. Use those
ideas to design a new piece.
Never copy its melody and
never use the recording
itself.

1. Watch and listen to the
whole video first. List what a
viewer should feel at each
moment, with timestamps. Pick
the one moment that matters
most.

2. Decide where music plays
and where it stops. My best
line or punchline gets silence
or a lot of room. Tell me the
plan in a short table, then
keep going.

3. Make two clearly different
musical ideas. Describe the
pulse, the instruments and
what changes when. No artist
names. No cheerful ad music,
no bouncy plucks and no tidy
logo ending unless the video
earns it.

4. Test both against the same
line. Keep the better one.
Find the real hits in the
recording and line them up
with my words and cuts. Do not
trust the timestamps you asked
for.

5. Do not change my voice, my
sound effects, the picture or
the length. Music can play
under my voice, easy to hear,
but every word must stay
clear. If my video already has
music in it, tell me before
you add more.

6. Listen to the finished mix
from start to end. Fix
anything corny, late, buried
or covering a word.

Give me the finished video,
the music alone as a WAV, and
three lines on what you chose
and why. If you could not
hear, make or check something,
say so.
```

Then talk to it like an editor: "the ending is corny", "stop the music before the last line", "I can't hear the drums".

The same text is in [paste-in.txt](paste-in.txt).

## Codex: install the full skill

The skill goes deeper than the box above. It has the method for judging and fixing weak music, a tool that checks the
mix, and a player that lets you compare versions with a volume slider for each one.

**1. Paste this into Codex:**

```text
$skill-installer install https://github.com/christianjohnston-ai/chatgpt-video-music/tree/main/score-to-picture
```

It may ask to use the network. Allow it.

**2. Start a new chat, attach your video (and a song you like, if you have one), and send:**

```text
Use $score-to-picture to score this video. If I attached a song, reverse engineer it and design something new from it. Work out what the viewer should feel and make the strongest version. Give me a player to compare it with the original.
```

If Codex does not know the skill yet, restart it.

It uses `ffmpeg` to edit the sound. If your computer does not have it, Codex will tell you how to install it.

**To update later:** delete the folder `~/.codex/skills/score-to-picture` and run step 1 again.

## ChatGPT Business, Enterprise, Healthcare or Edu: upload the skill

Download [score-to-picture.zip](score-to-picture.zip). In ChatGPT, open **Plugins** in the sidebar, then the **Skills** tab, then
**Add**, then **Upload from your computer**. OpenAI lists uploads for these plans. On other plans, use the box above or
Codex.

## Good to know

- **Instrumental only.** Sound does not make songs with singing, and it will not copy a named artist.
- **The song you attach is only a reference.** Your AI studies it and writes a new brief from it. The Sound tool never
  gets the recording, and the skill tells it not to copy the melody.
- **No song file?** Describe what you like about it instead.
- **Music already in your video?** It cannot cleanly remove it. Export your video again without the music first.
- **It will not nail your taste every time.** The first try on a real video came back sounding like elevator music. Say
  what is wrong in plain words and let it try a different idea.
- Read OpenAI's terms before you use the music in paid ads or client work.

## What is in here

- `paste-in.txt`: the copy-paste version for ChatGPT.
- `score-to-picture/`: the full skill. `SKILL.md` is the method, `references/` has the taste, editing and mixing notes, and
  `scripts/` has the mix checker and the comparison player.
- `score-to-picture.zip`: the same folder, zipped for upload.

MIT licensed, see [LICENSE](LICENSE).
