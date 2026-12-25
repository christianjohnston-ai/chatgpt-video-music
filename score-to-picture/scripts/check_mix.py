#!/usr/bin/env python3
"""Read-only local mix measurements. Requires Python 3, NumPy, FFmpeg and FFprobe."""
import argparse
import json
import math
import re
import subprocess
from pathlib import Path
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy is needed for PCM measurements. Alternatively use FFmpeg ebur128 directly.")

RATE = 48000


def run(*args):
    result = subprocess.run(list(map(str, args)), capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace")[-500:])
    return result.stdout


def measure(path):
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path))
    fields = "codec_name start_time duration sample_rate channels width height avg_frame_rate r_frame_rate nb_frames".split()
    report = {"file": path.name, "container_s": info["format"].get("duration")}
    for stream in info["streams"]:
        kind = stream["codec_type"]
        if kind in ("video", "audio") and not stream.get("disposition", {}).get("attached_pic"):
            report.setdefault(kind, {k: stream[k] for k in fields if k in stream})
    if "audio" not in report:
        raise ValueError(f"No audio stream in {path.name}")
    command = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", "-i", str(path),
               "-map", "0:a:0", "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"]
    process = subprocess.run(command, capture_output=True)
    log = process.stderr.decode(errors="replace")
    if process.returncode:
        raise ValueError(log[-500:])
    for key, label in (("integrated_lufs", "I"), ("true_peak_dbtp", "Peak")):
        match = re.findall(r"^\s+" + label + r":\s+([+-]?(?:\d+(?:\.\d+)?|inf))", log, re.M)
        if not match:
            raise ValueError("Cannot parse FFmpeg ebur128 summary. Check filter support.")
        report[key] = float(match[-1]) if "inf" not in match[-1] else None
    return report


def pcm(path, start, length):
    raw = run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-ss", f"{start:.9f}", "-i", path,
              "-t", f"{length:.9f}", "-map", "0:a:0", "-ar", RATE, "-ac", 2, "-f", "f32le", "-")
    return np.frombuffer(raw, dtype="<f4").reshape(-1, 2).astype(float)


def timing(a, b):
    """Dominant common audio near zero. Positive lag means the mix trails the base."""
    n = min(len(a), len(b))
    if n < RATE//3:
        return None
    x, y = (t[:n].mean(axis=1) for t in (a, b))
    scale = np.sqrt(np.sum(x*x) * np.sum(y*y))
    if scale < n*1e-8:
        return None
    size = 1 << (2*n-1).bit_length()
    fft = np.fft.rfft
    corr = np.fft.irfft(fft(x, size) * fft(y, size).conj(), size) / scale
    width = RATE//8
    values = np.r_[corr[-width:], corr[:width+1]]
    idx = int(np.argmax(np.abs(values)))
    score = float(values[idx])
    return {"correlation": round(score, 3),
            "estimated_mix_lag_ms": round((idx-width)*1000/RATE, 3) if abs(score) >= .5 else None}


def window(value):
    try:
        a, b = map(float, value.split(":"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use START:END in seconds") from exc
    if not (0 <= a < b and math.isfinite(b)):
        raise argparse.ArgumentTypeError("Expected a positive time span")
    return a, b


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mix", type=Path, help="Finished video or audio file")
    p.add_argument("--base", type=Path, help="Same-speed original dialogue and effects")
    p.add_argument("--music", type=Path, help="Printed music-only track aligned at zero")
    p.add_argument("--music-gain-db", type=float, default=0, help="Trim applied to the music for window readings only")
    p.add_argument("--window", action="append", type=window, default=[], metavar="START:END")
    args = p.parse_args()
    files = {k: f.resolve() for k, f in (("mix", args.mix), ("base", args.base), ("music", args.music)) if f}
    if args.music_gain_db and not args.music:
        p.error("--music-gain-db requires --music")
    if not math.isfinite(args.music_gain_db):
        p.error("Supply a finite music gain")
    for f in files.values():
        if not f.is_file():
            p.error(f"File missing: {f}")
    reports = {key: measure(f) for key, f in files.items()}
    mix = reports["mix"]
    duration = float(mix["audio"].get("duration") or mix["container_s"] or 0)
    if duration <= 0:
        p.error("No usable duration. Inspect the source timestamps directly.")
    def read(a, b):
        return {key: pcm(f, a, b-a) for key, f in files.items()}
    out = {"sources": reports, "windows": [], "music_window_gain_db": args.music_gain_db}
    if args.base:
        out["alignment_samples"] = []
        span = min(2.0, duration)
        for part in sorted(set([0, (duration-span)/2, duration-span])):
            pair = {key: pcm(files[key], part, span) for key in ("mix", "base")}
            out["alignment_samples"].append({"start_s": round(part, 4), "match": timing(pair["mix"], pair["base"])})
    for a, b in args.window:
        if b > duration+0.001:
            p.error(f"{b} s goes beyond {duration} s")
        segment = {"seconds": [a, b], "rms_dbfs": {}, "decoded_frames_48k": {}}
        # Accumulate energy in short blocks so a long selection doesn't fill memory.
        power = dict.fromkeys(files, 0.)
        count = dict.fromkeys(files, 0)
        mono_power = 0.
        cursor = a
        while cursor < b-1e-8:
            end = min(cursor+20, b)
            for key, x in read(cursor, end).items():
                power[key] += float(np.sum(x*x))
                count[key] += len(x)
                if key == "mix":
                    mono_power += float(np.sum(x.mean(axis=1)**2))
            cursor = end
        for key in files:
            segment["decoded_frames_48k"][key] = count[key]
            gain = args.music_gain_db if key == "music" else 0
            segment["rms_dbfs"][key] = (None if not count[key] else "-inf" if not power[key] else
                                         round(10*math.log10(power[key]/(2*count[key]))+gain, 2))
        segment["mix_mono_delta_db"] = (None if not power["mix"] else "-inf" if not mono_power else
                                          round(10*math.log10(2*mono_power/power["mix"]), 3))
        out["windows"].append(segment)
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, OverflowError) as error:
        raise SystemExit(str(error))
