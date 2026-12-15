"""Validate Arabic phrase timings. Print start-inclusive, end-exclusive frame ranges."""
import argparse, csv, json, math, sys
from pathlib import Path

def timeline(data, fps, total):
    groups = data.get("groups") if isinstance(data, dict) else data
    if not groups or fps <= 0 or total <= 0 or not math.isfinite(fps):
        raise ValueError("Check groups, fps and duration")
    last = 0
    frame = lambda x: math.ceil(x * fps - 1e-8)
    for i, g in enumerate(groups, 1):
        stop = g["end"]
        if not g["words"] or frame(stop) > total:
            raise ValueError(f"Check group {i} and film end")
        prev = -1
        for word in g["words"]:
            a, b = word["start"], word["end"]
            name = word["text"].strip()
            if not name or not last <= a < b <= stop or not prev < frame(a) < frame(stop):
                raise ValueError(f"Check word {name!r} in group {i}")
            prev, last = frame(a), b
            yield i, name, prev, frame(stop)
        last = stop

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("input", type=Path)
    cli.add_argument("fps", type=float)
    cli.add_argument("frames", type=int)
    args = cli.parse_args()
    try:
        words = list(timeline(json.loads(args.input.read_text(encoding="utf-8-sig")), args.fps, args.frames))
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as err:
        cli.error(str(err))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["group", "word", "show", "hide"])
    writer.writerows(words)
