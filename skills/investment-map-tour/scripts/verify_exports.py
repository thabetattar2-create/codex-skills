"""Check a map-tour master and viewing copy using FFprobe and FFmpeg."""

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
import subprocess
import sys


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, encoding="utf8", errors="replace")
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"{args[0]} exited {result.returncode}")
    return result.stdout


def require(condition, message):
    if not condition:
        raise ValueError(message)


def probe(binary, file):
    data = json.loads(run([binary, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(file)]))
    videos = [s for s in data["streams"] if s["codec_type"] == "video" and
              not s.get("disposition", {}).get("attached_pic")]
    require(len(videos) == 1, f"{file.name}: expected one picture track, found {len(videos)}")
    video = videos[0]
    video_duration = video.get("duration")
    if video_duration in (None, "N/A"):
        video_duration = data["format"].get("duration")
    require(video_duration not in (None, "N/A"), f"{file.name}: cannot determine duration")
    fps = Fraction(video["avg_frame_rate"])
    require(fps > 0, f"{file.name}: invalid frame rate")
    sar = video.get("sample_aspect_ratio")
    pixel_ratio = Fraction(sar.replace(":", "/")) if sar not in (None, "N/A", "0:1") else Fraction(1)
    return {
        "size": (video["width"], video["height"]),
        "aspect": Fraction(video["width"], video["height"]) * pixel_ratio,
        "fps": fps, "duration": float(video_duration), "frames": video.get("nb_frames"),
        "audio": [s for s in data["streams"] if s["codec_type"] == "audio"],
    }


def decode(binary, file):
    progress = run([binary, "-nostdin", "-hide_banner", "-v", "error", "-xerror", "-err_detect", "explode",
                    "-progress", "pipe:1", "-nostats", "-i", str(file), "-map", "0:V:0", "-map", "0:a?",
                    "-fps_mode", "passthrough", "-f", "null", "-"])
    stats = dict(line.split("=", 1) for line in progress.splitlines() if "=" in line)
    require(stats.get("progress") == "end", f"{file.name}: decoder did not reach the end")
    count = int(stats["frame"])
    require(count > 0, f"{file.name}: decoded no picture frames")
    return count


def audio_hashes(binary, file):
    return run([binary, "-nostdin", "-v", "error", "-i", str(file), "-map", "0:a", "-c:a", "copy",
                "-f", "streamhash", "-hash", "sha256", "-"]).strip().splitlines()


def size_arg(text):
    try:
        width, height = map(int, text.lower().split("x"))
        if min(width, height) > 0:
            return width, height
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("use positive dimensions, e.g. 3462x2308")


def verify(args):
    files = [args.master, args.preview]
    require(not files[0].samefile(files[1]), "master and preview point to the same file")
    master, preview = streams = [probe(args.ffprobe, file) for file in files]
    require(master["fps"] == preview["fps"], "master and preview have different frame rates")
    require(master["aspect"] == preview["aspect"], "master and preview have different display aspect ratios")
    require(len(master["audio"]) == len(preview["audio"]), "master and preview have different audio track counts")
    if args.require_audio or args.same_audio:
        require(master["audio"], "expected a soundtrack, found no audio")
    if args.fps is not None:
        require(master["fps"] == args.fps, f'expected {args.fps} fps, got {master["fps"]}')
    # Allow half a picture frame or one millisecond for container time-base rounding.
    tolerance = max(.001, .5 / float(master["fps"]))
    require(abs(master["duration"]-preview["duration"]) <= tolerance, "picture-track durations differ")
    for file, info, expected_size in zip(files, streams, [args.master_size, args.preview_size]):
        if expected_size:
            require(info["size"] == expected_size, f'{file.name}: expected {expected_size}, got {info["size"]}')
        if args.seconds is not None:
            require(math.isclose(info["duration"], args.seconds, rel_tol=0, abs_tol=tolerance),
                    f'{file.name}: expected {args.seconds}s, got {info["duration"]}s')
    for i, (a, b) in enumerate(zip(master["audio"], preview["audio"]), 1):
        require(a.get("channels") == b.get("channels"), f"audio {i}: channel counts differ")
        if a.get("duration") not in (None, "N/A") and b.get("duration") not in (None, "N/A"):
            # AAC padding can vary by one packet between muxers.
            require(abs(float(a["duration"])-float(b["duration"])) <= max(tolerance,.05),
                    f"audio {i}: durations differ")
    decoded = []
    for file, info in zip(files, streams):
        frames = decode(args.ffmpeg, file)
        if info["frames"] not in (None, "N/A"):
            require(frames == int(info["frames"]), f"{file.name}: decoded count differs from stream header")
        decoded.append(frames)
        w, h = info["size"]
        print(f'{file.name}: {w}x{h}, {info["fps"]} fps, {info["duration"]:.3f}s, '
              f'{frames} decoded frames, {len(info["audio"])} audio tracks', flush=True)
    require(decoded[0] == decoded[1], "decoded frame counts differ")
    if args.same_audio:
        original, copy = [audio_hashes(args.ffmpeg, file) for file in files]
        require(len(original) == len(master["audio"]) and original == copy, "copied soundtrack payloads differ")
        print("Matching compressed soundtrack SHA-256:", *original, sep="\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, epilog="Both picture tracks and all audio tracks are "
                               "decoded in full. Returns exit code 1 for failed checks.")
    p.add_argument("master", type=Path, help="Full-resolution film")
    p.add_argument("preview", type=Path, help="Lightweight viewing copy of the same cut")
    p.add_argument("--master-size", type=size_arg, help="Expected master dimensions, e.g. 3462x2308")
    p.add_argument("--preview-size", type=size_arg, help="Expected preview dimensions, e.g. 1152x768")
    p.add_argument("--fps", type=Fraction, help="Expected rate, e.g. 48 or 30000/1001")
    p.add_argument("--seconds", type=float, help="Expected picture duration in seconds")
    p.add_argument("--require-audio", action="store_true", help="Require at least one audio track")
    p.add_argument("--same-audio", action="store_true", help="Check SHA-256 of each copied audio payload")
    p.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable (default: ffmpeg on PATH)")
    p.add_argument("--ffprobe", default="ffprobe", help="FFprobe executable (default: ffprobe on PATH)")
    args = p.parse_args()
    try:
        verify(args)
    except (OSError, ValueError, KeyError, ZeroDivisionError) as exc:
        print(f"Verification failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
