import argparse
import csv
import html
import json
from pathlib import Path


SHOT_LINKS = {
    "01-question": (["E01", "E02"], ["R01", "R02"], []),
    "02-water-insert": (["E01"], ["R01", "R02"], []),
    "03-title": (["E18", "E29"], ["R01", "R37"], []),
    "04-map": (["E19", "E31"], ["R01"], ["V01"]),
    "05-sites": (["E16", "E19", "E31"], ["R01", "R37"], ["V01"]),
    "06-section": (["E01", "E07", "E08"], ["R01", "R02"], ["V03"]),
    "07-wheel": (["E04", "E05", "E07", "E08"], ["R01", "R02"], ["V02", "V03"]),
    "08-core": (["E04", "E05", "E06"], ["R02"], ["V09", "V10"]),
    "09-assembly": (["E04", "E05"], ["R02", "R03", "R04"], ["V09", "V10"]),
    "10-lift": (["E01", "E03", "E07"], ["R01", "R02", "R08"], ["V03", "V08"]),
    "11-cell": (["E07"], ["R01", "R02"], ["V02", "V03"]),
    "12-crest": (["E07"], ["R01", "R02"], ["V03"]),
    "13-channel": (["E08", "E18"], ["R01"], ["V03"]),
    "14-real-channel": (["E08"], ["R01"], ["V03"]),
    "15-network": (["E08", "E18", "E19"], ["R01", "R07"], ["V01", "V03"]),
    "16-gardens": (["E18"], ["R01", "R09"], ["V04", "V05", "V06"]),
    "17-umm-today": (["E18", "E31"], ["R01"], ["V04"]),
    "18-umm-history": (["E18", "E19", "E20"], ["R01", "R09", "R14"], ["V04", "V05"]),
    "19-arnaout": (["E18", "E31"], ["R01"], []),
    "20-baths": (["E18", "E22"], ["R01", "N03"], []),
    "21-azm": (["E21", "E22", "E23", "E24", "E27", "E28"], ["N01", "N02", "N03"], ["N01-9", "N02-97", "N02-102", "N03-76", "N03-77", "N03-81"]),
    "22-mills": (["E18", "E19"], ["R01", "R09"], ["V01", "V07", "V08"]),
    "23-origins": (["E09", "E10", "E11", "E12"], ["R09", "R11", "R12"], []),
    "24-history": (["E09", "E10", "E11", "E12", "E13", "E14"], ["R02", "R09", "R11", "R12", "R46"], []),
    "25-archive": (["E19", "E20"], ["R01", "R14", "R17", "R27"], ["V01", "LOC"]),
    "26-fugmann": (["E20"], ["R02", "R14", "R17"], ["V09"]),
    "27-craft": (["E30"], ["R01", "R39"], []),
    "28-closing": (["E08", "E18", "E29", "E30"], ["R01", "R37", "R39"], ["V03", "V04"]),
    "29-end": (["E29"], ["R37"], []),
    "30-credits": ([], [], []),
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def find_one(root, candidates):
    for pattern in candidates:
        matches = sorted(root.glob(pattern))
        if matches:
            return matches[-1]
    raise FileNotFoundError(f"No match for {candidates}")


def certainty_group(text, item_id):
    if item_id == "E26" or "غير مثبت" in text:
        return "unverified"
    if any(word in text for word in ("اختلاف", "يحتاج", "ترجيح", "منقول")):
        return "conditional"
    if "تاريخي" in text or item_id in {"E16", "E17", "E19", "E20", "E28"}:
        return "historical_snapshot"
    return "verified"


def make_node(node_id, node_type, label, data=None):
    return {"id": node_id, "type": node_type, "label": label, "data": data or {}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    root = Path(args.archive)
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)

    evidence_path = find_one(root, ["**/نواعير_حماة_الماء_والمدينة_v09/research/02_سجل_الأدلة.json", "**/02_سجل_الأدلة.json"])
    sources_path = find_one(root, ["**/نواعير_حماة_الماء_والمدينة_v09/research/05_سجل_المصادر.json", "**/05_سجل_المصادر.json"])
    visuals_path = find_one(root, ["**/نواعير_حماة_الماء_والمدينة_v09/research/فهرس_المواد_البصرية.json", "**/فهرس_المواد_البصرية.json"])
    timeline_path = find_one(root, ["**/نواعير_حماة_الماء_والمدينة_v09/project/timeline.json"])
    research_scenes_path = find_one(root, ["**/نواعير حماة — ملف البحث والإخراج — v06/03_خطة_المشاهد.json", "**/03_خطة_المشاهد.json"])

    evidence = load(evidence_path)
    sources = load(sources_path)
    visuals = load(visuals_path)
    timeline = load(timeline_path)
    research_scenes = load(research_scenes_path)
    final_scenes = timeline.get("shots", timeline if isinstance(timeline, list) else [])

    nodes, edges = [], []
    evidence_by_id = {item["id"]: item for item in evidence}
    sources_by_id = {item["id"]: item for item in sources}
    visuals_by_id = {item["id"]: item for item in visuals}

    for item in evidence:
        data = dict(item)
        data["certainty_group"] = certainty_group(item.get("certainty", ""), item["id"])
        nodes.append(make_node(item["id"], "claim", item.get("claim", item["id"]), data))
        raw = item.get("source", "").replace("،", ";")
        for source_id in sources_by_id:
            if source_id in raw:
                edges.append({"from": item["id"], "to": source_id, "type": "claim_cites_source"})

    for item in sources:
        nodes.append(make_node(item["id"], "source", item.get("title", item["id"]), item))

    for item in visuals:
        nodes.append(make_node(item["id"], "visual", item.get("title", item["id"]), item))
        if item.get("source"):
            edges.append({"from": item["id"], "to": item["source"], "type": "visual_derived_from_source"})

    for item in research_scenes:
        node_id = f'RESEARCH-{item["id"]}'
        nodes.append(make_node(node_id, "scene", item.get("title", item["id"]), {**item, "stage": "research_plan"}))
        for source_id in sources_by_id:
            if source_id in item.get("source", ""):
                edges.append({"from": node_id, "to": source_id, "type": "scene_cites_source"})

    rows = []
    missing = []
    for scene in final_scenes:
        sid = scene["id"]
        node_id = f"FINAL-{sid}"
        claims, source_ids, visual_ids = SHOT_LINKS.get(sid, ([], [], []))
        data = {**scene, "stage": "final_montage", "claims": claims, "sources": source_ids, "visuals": visual_ids}
        nodes.append(make_node(node_id, "scene", scene.get("main") or scene.get("chapter") or sid, data))
        for claim_id in claims:
            edges.append({"from": node_id, "to": claim_id, "type": "scene_supports_claim"})
        for source_id in source_ids:
            edges.append({"from": node_id, "to": source_id, "type": "scene_cites_source"})
        for visual_id in visual_ids:
            edges.append({"from": node_id, "to": visual_id, "type": "scene_uses_visual"})
        if not claims and scene.get("kind") not in {"credits"}:
            missing.append({"scene": sid, "issue": "no_claim_link"})
        missing_refs = [x for x in source_ids if x not in sources_by_id]
        missing_visuals = [x for x in visual_ids if x not in visuals_by_id]
        if missing_refs:
            missing.append({"scene": sid, "issue": "missing_source_nodes", "ids": missing_refs})
        if missing_visuals:
            missing.append({"scene": sid, "issue": "missing_visual_nodes", "ids": missing_visuals})
        certainty = sorted({evidence_by_id[c].get("certainty", "") for c in claims if c in evidence_by_id})
        limits = [evidence_by_id[c].get("limit", "") for c in claims if c in evidence_by_id]
        rows.append({
            "scene_id": sid,
            "start_seconds": scene.get("start_seconds", ""),
            "end_seconds": scene.get("end_seconds", ""),
            "kind": scene.get("kind", ""),
            "title": scene.get("main") or scene.get("chapter") or sid,
            "claims": ";".join(claims),
            "sources": ";".join(source_ids),
            "visuals": ";".join(visual_ids),
            "certainty": " | ".join(certainty),
            "limits": " | ".join(limits),
            "status": "gap" if any(m["scene"] == sid for m in missing) else "linked",
        })

    graph = {
        "project": "Hama Governorate Norias UNESCO and Montage",
        "scope": "Hama Governorate inventory; selected serial nomination components",
        "inputs": {
            "evidence": str(evidence_path),
            "sources": str(sources_path),
            "visuals": str(visuals_path),
            "research_scenes": str(research_scenes_path),
            "timeline": str(timeline_path),
        },
        "nodes": nodes,
        "edges": edges,
    }
    (out / "reference-network.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")

    with (out / "scene-reference-matrix.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "claims": len(evidence),
        "sources": len(sources),
        "visuals": len(visuals),
        "research_scenes": len(research_scenes),
        "final_scenes": len(final_scenes),
        "edges": len(edges),
        "gaps": missing,
        "carry_forward": {
            "required_visuals": ["V04", "V05", "V06"],
            "required_evidence": ["E11", "E12", "E18"],
            "rules": ["preserve_gardens", "preserve_apamea", "use_precise_masks"],
        },
    }
    (out / "network-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    row_html = "".join(
        "<tr>" + "".join(f"<td>{html.escape(str(row[key]))}</td>" for key in ("scene_id", "title", "claims", "sources", "visuals", "status")) + "</tr>"
        for row in rows
    )
    page = f'''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><title>شبكة مراجع نواعير محافظة حماة</title>
<style>body{{font-family:Arial;margin:32px;color:#1d2630}}h1,h2{{color:#000}}.stats{{display:flex;gap:12px;flex-wrap:wrap}}.stat{{background:#eef4f8;padding:12px 18px;border-radius:8px}}table{{border-collapse:collapse;width:100%;font-size:13px}}th{{background:#17365d;color:white}}th,td{{border:1px solid #d9d9d9;padding:8px;vertical-align:top}}tr:nth-child(even){{background:#f6f8fa}}.gap{{color:#9c0006}}</style>
<h1>شبكة المراجع والمونتاج لنواعير محافظة حماة</h1><p>النطاق: جرد المحافظة، مع مكونات منتقاة للترشيح المتسلسل.</p>
<div class="stats"><div class="stat">الادعاءات: {len(evidence)}</div><div class="stat">المصادر: {len(sources)}</div><div class="stat">المرئيات: {len(visuals)}</div><div class="stat">مشاهد المونتاج: {len(final_scenes)}</div><div class="stat">الفجوات: {len(missing)}</div></div>
<h2>مصفوفة المشاهد</h2><table><thead><tr><th>المشهد</th><th>العنوان</th><th>الادعاءات</th><th>المصادر</th><th>المرئيات</th><th>الحالة</th></tr></thead><tbody>{row_html}</tbody></table>
<h2>قواعد الاستمرار</h2><ul><li>إبقاء البساتين V04 وV05 وV06.</li><li>إبقاء شاهدي أفاميا E11 وE12 منفصلين.</li><li>تحديد العناصر بقناع دقيق لا بدائرة عامة.</li><li>عدم تحويل الفرضيات إلى حقائق بسبب ظهورها في المونتاج.</li></ul></html>'''
    (out / "reference-network.html").write_text(page, encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
