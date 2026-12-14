#!/usr/bin/env python3
"""Read-only structural montage audit. Does not decode or visually inspect media."""
import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def valid_range(start, end):
    return is_int(start) and is_int(end) and 0 <= start < end


def merge_ranges(ranges):
    merged = []
    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def missing_ranges(required, used):
    result = []
    for start, end in merge_ranges(required):
        cursor = start
        for lo, hi in merge_ranges(used):
            if hi <= cursor or lo >= end:
                continue
            if lo > cursor:
                result.append([cursor, min(lo, end)])
            cursor = max(cursor, min(hi, end))
            if cursor >= end:
                break
        if cursor < end:
            result.append([cursor, end])
    return result


def audit(data, manifest_path, delivery=False):
    errors, warnings = [], []
    root = Path(data.get("project_root", "."))
    if not root.is_absolute():
        root = Path(manifest_path).resolve().parent / root
    root = root.resolve()

    def error(code, detail):
        errors.append({"code": code, "detail": detail})

    def warning(code, detail):
        warnings.append({"code": code, "detail": detail})

    def local_file(raw, label):
        if not isinstance(raw, str) or not raw.strip():
            error("missing_path", label)
            return None
        path = Path(raw)
        path = path if path.is_absolute() else root / path
        if not path.is_file():
            error("missing_file", f"{label}: {path}")
            return None
        return path

    def by_id(items, label):
        result = {}
        for item in items:
            identifier = item.get("id")
            if not isinstance(identifier, str) or not identifier:
                error("missing_id", label)
                continue
            if identifier in result:
                error("duplicate_id", f"{label}: {identifier}")
            result[identifier] = item
        return result

    if data.get("schema_version") != 1:
        error("schema_version", "Expected schema_version=1")
    try:
        fps = Fraction(str(data["fps"]))
        if fps <= 0:
            raise ValueError("non-positive fps")
    except (KeyError, ValueError, ZeroDivisionError):
        error("fps", "fps must be positive, e.g. 24 or 24000/1001")
        fps = Fraction(1)
    canvas = data.get("canvas", [])
    safe = data.get("safe_rect", [])
    valid_canvas = len(canvas) == 2 and all(is_int(x) and x > 0 for x in canvas)
    if not valid_canvas:
        error("canvas", "Expected positive integer [width,height]")
    valid_safe = (len(safe) == 4 and all(isinstance(x, (int, float)) and math.isfinite(x) for x in safe)
                  and safe[0] < safe[2] and safe[1] < safe[3])
    if not valid_safe:
        error("safe_rect", "Expected [left,top,right,bottom]")
    elif valid_canvas and not (0 <= safe[0] < safe[2] <= canvas[0] and 0 <= safe[1] < safe[3] <= canvas[1]):
        error("safe_rect", "Safe rectangle exceeds canvas")

    assets = by_id(data.get("assets", []), "asset")
    facts = by_id(data.get("facts", []), "fact")
    shots = data.get("shots", [])
    shot_index = by_id(shots, "shot")
    if not shots:
        error("empty_timeline", "No shots to audit")
    used_assets, used_facts = set(), set()
    ranges = defaultdict(list)
    cursor = 0
    for shot in shots:
        sid = shot.get("id", "unnamed")
        frames = shot.get("frames")
        start = shot.get("start_frame")
        if not is_int(start) or start != cursor:
            error("timeline_gap_or_overlap", f"{sid}: start={start}, expected={cursor}")
        if not is_int(frames) or frames <= 0:
            error("shot_frames", f"{sid}: {frames}")
            continue
        cursor += frames
        for aid in shot.get("asset_ids", []):
            used_assets.add(aid)
        for entry in shot.get("source_ranges", []):
            aid = entry.get("asset_id")
            lo, hi = entry.get("in_frame"), entry.get("out_frame")
            used_assets.add(aid)
            if not valid_range(lo, hi):
                error("source_range", f"{sid}/{aid}: {lo},{hi}")
            else:
                ranges[aid].append([lo, hi])
        used_facts.update(shot.get("fact_ids", []))
        for label in shot.get("text_bounds", []):
            bbox = label.get("bbox", [])
            valid_bbox = (len(bbox) == 4 and all(isinstance(x, (int, float)) and math.isfinite(x) for x in bbox)
                          and bbox[0] < bbox[2] and bbox[1] < bbox[3])
            if not valid_bbox:
                error("text_bbox", f"{sid}: {label.get('text', '')}")
            elif valid_safe and not (safe[0] <= bbox[0] < bbox[2] <= safe[2] and safe[1] <= bbox[1] < bbox[3] <= safe[3]):
                error("text_outside_safe", f"{sid}: {label.get('text', '')}: {bbox}")
    expected = data.get("expected_total_frames")
    if expected is not None and (not is_int(expected) or cursor != expected):
        error("total_frames", f"actual={cursor}, expected={expected}")

    for aid in used_assets:
        if aid not in assets:
            error("unknown_asset", str(aid))
    coverage = []
    valid_statuses = {"approved", "reference_only", "rejected", "superseded", "pending"}
    for aid, asset in assets.items():
        status = asset.get("status")
        if status not in valid_statuses:
            error("asset_status", f"{aid}: {status}")
        if aid in used_assets:
            if status != "approved":
                error("unapproved_asset_used", f"{aid}: {status}")
            local_file(asset.get("path"), aid)
        if asset.get("must_use") and aid not in used_assets:
            error("required_asset_unused", aid)
        total = asset.get("total_frames")
        if total is not None and (not is_int(total) or total <= 0):
            error("asset_frames", aid)
            total = None
        used = ranges[aid]
        if total is not None and any(hi > total for lo, hi in used):
            error("source_out_of_bounds", f"{aid}: total={total}, used={used}")
        required = []
        for interval in asset.get("required_ranges", []):
            if not isinstance(interval, list) or len(interval) != 2 or not valid_range(*interval):
                error("required_range", f"{aid}: {interval}")
            elif total is not None and interval[1] > total:
                error("required_range_out_of_bounds", f"{aid}: {interval}")
            else:
                required.append(interval)
        missing = missing_ranges(required, used)
        if missing:
            error("required_action_missing", f"{aid}: {missing}")
        if asset.get("unique_ranges"):
            previous_end = -1
            for lo, hi in sorted(used):
                if lo < previous_end:
                    error("action_repeated", f"{aid}: overlaps at {lo}")
                previous_end = max(previous_end, hi)
        coverage.append({"asset_id": aid, "used": aid in used_assets,
                         "source_ranges": merge_ranges(used), "missing_required_ranges": missing})

    for fid in used_facts:
        if fid not in facts:
            error("unknown_fact", str(fid))
            continue
        fact = facts[fid]
        status = fact.get("status")
        if status not in {"approved", "calculated", "approximation", "target"}:
            error("fact_status", f"{fid}: {status}")
        if not fact.get("source") or fact.get("value") is None:
            error("fact_provenance", fid)
        if status in {"approximation", "target"} and not fact.get("display_qualifier"):
            error("fact_qualifier", fid)
        if status in {"calculated", "approximation"} and not (fact.get("assumptions") or fact.get("calculation")):
            error("fact_basis", fid)

    exports = data.get("clean_exports", [])
    counts = Counter(item.get("shot_id") for item in exports)
    if data.get("require_clean_exports"):
        for sid in shot_index:
            if counts[sid] != 1:
                error("clean_export_coverage", f"{sid}: count={counts[sid]}")
    for item in exports:
        sid = item.get("shot_id")
        if counts[sid] > 1:
            error("duplicate_clean_export", str(sid))
        if sid not in shot_index:
            error("unknown_clean_shot", str(sid))
            continue
        shot = shot_index[sid]
        if item.get("frames") != shot.get("frames") or item.get("start_frame") != shot.get("start_frame"):
            error("clean_timing", str(sid))
        if item.get("editorial_text") is not False:
            error("clean_editorial_text_flag", str(sid))
        path = local_file(item.get("path"), f"clean/{sid}")
        if path and path.stat().st_size == 0:
            error("empty_export", str(path))

    checks = data.get("manual_checks", [])
    if delivery and not checks:
        error("missing_manual_checks", "Delivery requires recorded visual and technical checks")
    for check in checks:
        label, status = check.get("id", "unnamed"), check.get("status")
        if status == "fail":
            error("manual_check_failed", label)
        elif status in {"pass", "not_applicable"}:
            if not check.get("evidence"):
                error("manual_check_evidence", label)
        elif status == "pending":
            (error if delivery else warning)("manual_check_pending", label)
        else:
            error("manual_check_status", f"{label}: {status}")

    return {"passed": not errors, "project": data.get("project_name"),
            "total_frames": cursor, "duration_seconds": float(Fraction(cursor, 1) / fps),
            "shot_count": len(shots), "clean_export_count": len(exports),
            "coverage": coverage, "errors": errors, "warnings": warnings,
            "limits": "Metadata audit only; no media decoding, visual review, traffic validation, or automatic proof of text removal."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--delivery", action="store_true")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
        report = audit(data, args.manifest, args.delivery)
        if args.report:
            if args.report.resolve() == args.manifest.resolve():
                raise ValueError("Report path must differ from the input manifest")
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError) as exc:
        print(f"Input/report error: {exc}", file=sys.stderr)
        return 2
    print(f"{'PASS' if report['passed'] else 'FAIL'}: {report['shot_count']} shots, "
          f"{report['total_frames']} frames, {report['duration_seconds']:.3f}s; "
          f"{len(report['errors'])} errors, {len(report['warnings'])} warnings")
    for item in report["errors"] + report["warnings"]:
        print(f"{item['code']}: {item['detail']}")
    print(report["limits"])
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
