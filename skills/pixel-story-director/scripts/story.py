"""Inspect a pixel story atlas or check an integer-frame shot list."""
import argparse, base64, csv, re
from pathlib import Path

def check(path, fps, total):
    if min(fps, total) <= 0:
        raise ValueError("Expected positive fps and frame count")
    cursor, state, ids = 0, None, set()
    with path.open(encoding="utf-8-sig", newline="") as src:
        for i, row in enumerate(csv.DictReader(src), 2):
            for key in "shot start end focus action in_state out_state sound".split():
                if not (row.get(key) or "").strip():
                    raise ValueError(f"line {i}: missing {key}")
            a, b = int(row["start"]), int(row["end"])
            if row["shot"] in ids or a != cursor or b <= a:
                raise ValueError(f"line {i}: duplicate shot, gap, overlap or invalid duration")
            if state is not None and row["in_state"] != state:
                raise ValueError(f"line {i}: incoming state must be {state}")
            ids.add(row["shot"])
            cursor, state = b, row["out_state"]
    if cursor != total:
        raise ValueError(f"Got {cursor} frames, expected {total}")
    print(f"{len(ids)} shots | {cursor} frames | {cursor/fps:.3f} s")

def frames(path, dest):
    images = re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)', path.read_text(encoding="utf-8"))
    if not images:
        raise ValueError("No WebP frames")
    dest.mkdir(parents=True, exist_ok=True)
    for i, encoded in enumerate(images, 1):
        data = base64.b64decode(encoded, validate=True)
        if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
            raise ValueError(f"Invalid frame {i}")
        out = dest / f"shot-{i:02}.webp"
        if out.exists() and out.read_bytes() == data:
            continue
        with out.open("xb") as file:
            file.write(data)
    print(f"{len(images)} frames")

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    sub = cli.add_subparsers(dest="mode", required=True)
    a = sub.add_parser("check")
    a.add_argument("csv", type=Path)
    a.add_argument("fps", type=int)
    a.add_argument("total", type=int)
    a = sub.add_parser("frames")
    a.add_argument("atlas", type=Path)
    a.add_argument("destination", type=Path)
    args = cli.parse_args()
    try:
        if args.mode == "check":
            check(args.csv, args.fps, args.total)
        else:
            frames(args.atlas, args.destination)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
