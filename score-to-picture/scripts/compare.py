#!/usr/bin/env python3
"""Build a self-contained score review page for one locked short video."""
import argparse
import base64
import hashlib
import json
import math
from pathlib import Path
import subprocess
import tempfile


def call(*args):
    result = subprocess.run(args, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip() or f"{args[0]} failed")
    return result.stdout


def stream(path, kind):
    if not path.is_file():
        raise ValueError(f"Missing input: {path}")
    data = call("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                "-select_streams", kind + ":0", "-show_streams", "-of", "json", path.resolve())
    streams = json.loads(data)["streams"]
    if not streams:
        raise ValueError(f"{path} has no {'audio' if kind == 'a' else 'picture'} stream")
    return streams[0]


def duration(path, kind):
    seconds = float(stream(path, kind).get("duration", 0))
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError(f"Unknown duration in {path}. Supply a timed MP4 or a PCM stem.")
    return seconds


def transcode(path, target, *settings):
    call("ffmpeg", "-v", "error", "-nostdin", "-xerror", "-protocol_whitelist", "file",
         "-i", path.resolve(), "-map_metadata", "-1", *settings, target)


def label(s):
    if not s.strip() or not s.isprintable():
        raise ValueError("Use non-empty printable titles, music labels and cue names.")
    return s.strip()


def pair(item):
    left, sep, right = item.partition("=")
    if not sep or not left.strip() or not right.strip():
        raise ValueError(f"Expected two values separated by '=' in {item!r}")
    return left, right


def build(args, folder):
    if args.out.exists():
        raise ValueError(f"Already exists: {args.out}. Choose a new output path.")
    if args.out.suffix.lower() != ".html" or not args.out.parent.is_dir():
        raise ValueError("Use an .html output path in an existing directory.")
    if len(args.music) > 3:
        raise ValueError("Compare one to three music stems per page.")
    names = ["Voice + FX"]
    paths = [args.base or args.cut]
    for item in args.music:
        name, file = pair(item)
        names.append(label(name))
        paths.append(Path(file))
    if len({k.casefold() for k in names}) < len(names):
        raise ValueError("Use distinct music labels. Voice + FX is reserved.")
    title = label(args.title or args.cut.stem)
    length = duration(args.cut, "v")
    times = []
    for item in args.cue:
        seconds, name = pair(item)
        t = float(seconds)
        if not 0 <= t < length or (times and times[-1][0] >= t):
            raise ValueError(f"Cues must increase within 0 to {length:.3f} seconds. Check {item!r}.")
        times.append([t, label(name)])
    if not times or times[0][0] > 0:
        times.insert(0, [0, "Opening" if times else "Full cut"])

    media = []
    fingerprint = hashlib.sha256()
    for i, path in enumerate(paths):
        audio = stream(path, "a")
        if i and audio["channels"] != 2:
            raise ValueError(f"{path} must be a stereo music-only stem.")
        # An embedded base with a shifted start would be silently moved by extraction.
        start = float(audio.get("start_time", 0))
        origin = float(stream(args.cut, "v").get("start_time", 0)) if path.resolve() == args.cut.resolve() else 0
        if abs(start - origin) > .025:
            raise ValueError(f"{path} starts {start-origin:+.3f}s from picture zero. Align the audio first.")
        wav = folder / f"{i}.flac"
        transcode(path, wav, "-map", "0:a:0", "-ar", "48000", "-ac", "2",
                  "-sample_fmt", "s16", "-c:a", "flac")
        actual = duration(wav, "a")
        if abs(actual - length) > .025:
            raise ValueError(f"{path} decoded to {actual:.3f}s, picture is {length:.3f}s. "
                             "Use full-length, aligned stems including the intended rests.")
        body = wav.read_bytes()
        fingerprint.update(body)
        media.append('<script type="application/octet-stream">' +
                     base64.b64encode(body).decode("ascii") + '</script>')

    movie = folder / "preview.mp4"
    transcode(args.cut, movie, "-map", "0:v:0", "-an", "-vf",
              "scale='min(iw,1024)':'min(ih,1024)':force_original_aspect_ratio=decrease:force_divisible_by=2",
              "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "22",
              "-movflags", "+faststart")
    if abs(duration(movie, "v") - length) > .025:
        raise ValueError("Preview changed the picture duration. Check the source timestamps.")
    config = dict(title=title, names=names, cues=times, duration=length,
                  key="score-review:" + fingerprint.hexdigest()[:24])
    template = (Path(__file__).resolve().parents[1] / "assets" / "compare.html").read_text(encoding="utf-8")
    html = template.replace("@@VIDEO@@", base64.b64encode(movie.read_bytes()).decode("ascii"))
    html = html.replace("@@AUDIO@@", "\n".join(media))
    html = html.replace("@@CONFIG@@", json.dumps(config, ensure_ascii=True).replace("<", "\\u003c"))
    with args.out.open("x", encoding="utf-8") as out:
        out.write(html)
    print(f"{args.out.resolve()} • {length:.3f}s • {len(paths)-1} music choice(s)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cut", type=Path)
    parser.add_argument("--base", type=Path, help="Voice and effects. Defaults to the cut's first audio track.")
    parser.add_argument("--music", action="append", required=True, metavar="LABEL=STEM")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--title")
    parser.add_argument("--cue", action="append", default=[], metavar="SECONDS=NAME")
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory(prefix="score-review-") as tmp:
            build(args, Path(tmp))
    except (OSError, ValueError) as error:
        parser.error(str(error))
