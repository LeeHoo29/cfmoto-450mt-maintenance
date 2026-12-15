#!/usr/bin/env python3
"""
CFMOTO 450MT Card QA & Contact-Sheet Generator
===============================================
Validates hotspots.json & source panels against all data-discipline rules
and renders a contact sheet (--contact-sheet /tmp/qa.jpg) for visual audit.
"""
import argparse
import json
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotate_part as ap  # noqa: E402
import render_all_cards as rac  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="QA hotspots.json and generate contact sheet")
    parser.add_argument(
        "--skill-root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to cfmoto-450mt-maintenance skill directory",
    )
    parser.add_argument("--contact-sheet", required=True, help="Output contact sheet JPG path")
    args = parser.parse_args()

    skill_root = Path(args.skill_root).resolve()
    hs_path = skill_root / "assets" / "hotspots.json"
    db = json.loads(hs_path.read_text(encoding="utf-8"))

    hard_errors = []

    if not db.get("version"):
        hard_errors.append("Missing top-level 'version' in hotspots.json")
    if not isinstance(db.get("changelog"), list) or not db["changelog"]:
        hard_errors.append("Missing non-empty 'changelog' list in hotspots.json")

    panels_seen = {}
    total_hs = 0
    for diag_id, diag_obj in db.get("diagrams", {}).items():
        for hs_key, hs in diag_obj.get("hotspots", {}).items():
            total_hs += 1
            pf = hs.get("panel_file", "")
            full_pf = skill_root / pf
            if not full_pf.exists():
                hard_errors.append(f"{hs_key}: missing panel_file {pf}")
                continue
            im = Image.open(full_pf)
            w, h = im.size
            title = hs.get("title", "")
            spec = hs.get("spec", "")
            if len(title) > 30:
                hard_errors.append(f"{hs_key}: title length {len(title)} > 30 ({title})")
            if len(spec) > 44:
                hard_errors.append(f"{hs_key}: spec length {len(spec)} > 44 ({spec})")
            zb = hs.get("zoom_box")
            if not zb or len(zb) != 4:
                hard_errors.append(f"{hs_key}: missing or invalid zoom_box")
            else:
                x0, y0, x1, y1 = zb
                if x0 < 18 or y0 < 18:
                    hard_errors.append(f"{hs_key}: zoom_box x0/y0 ({x0},{y0}) < 18")
                if x1 > w or y1 > h:
                    hard_errors.append(f"{hs_key}: zoom_box ({x1},{y1}) exceeds image ({w},{h})")
                for idx, anc in enumerate(hs.get("anchors", [])):
                    ax, ay = anc[0], anc[1]
                    if not (x0 <= ax <= x1 and y0 <= ay <= y1):
                        hard_errors.append(f"{hs_key}: anchor[{idx}] ({ax},{ay}) outside zoom_box {zb}")
            panels_seen.setdefault(pf, []).append((hs_key, hs.get("anchors", [])))

    for pf, items in panels_seen.items():
        if len(items) > 1:
            all_anc = [(k, a[0], a[1], a[2]) for k, ancs in items for a in ancs]
            for i in range(len(all_anc)):
                for j in range(i + 1, len(all_anc)):
                    k1, x1, y1, r1 = all_anc[i]
                    k2, x2, y2, r2 = all_anc[j]
                    dist = math.hypot(x1 - x2, y1 - y2)
                    if dist < (r1 + r2) * 0.85:
                        hard_errors.append(
                            f"{pf}: overlapping circles {k1}({x1},{y1},r={r1}) vs {k2}({x2},{y2},r={r2}) dist={dist:.1f}"
                        )

    cards = rac.group_hotspots_by_panel(db)
    sources_db = db.get("sources", {})
    thumbs = []
    tw, th = 360, 408
    for c in cards:
        im = Image.open(skill_root / c["panel_file"]).convert("RGB")
        wm, _, _ = ap.format_provenance(c["hotspots"], sources_db)
        card_im = ap.render_single_zoom_card(im, c["hotspots"], is_manual_panel=True, watermark=wm)
        if card_im.size != (1080, 1224):
            hard_errors.append(f"{c['card_id']}: unexpected canvas size {card_im.size}")
        thumbs.append((c["card_id"], card_im.resize((tw, th), Image.Resampling.LANCZOS)))

    cols = 6
    rows = math.ceil(len(thumbs) / cols)
    pad = 12
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (241, 245, 249))
    draw = ImageDraw.Draw(sheet)
    for idx, (cid, tim) in enumerate(thumbs):
        r, col_i = divmod(idx, cols)
        px = pad + col_i * (tw + pad)
        py = pad + r * (th + pad)
        sheet.paste(tim, (px, py))
        draw.rectangle([px + 4, py + 4, px + 96, py + 24], fill=(15, 23, 42))
        draw.text((px + 8, py + 7), cid, fill=(255, 255, 255))

    out_cs = Path(args.contact_sheet).resolve()
    out_cs.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_cs, format="JPEG", quality=90, optimize=True)

    print(f"QA 检查完成：共 {len(cards)} 张卡片 / {total_hs} 个热区 | 发现 {len(hard_errors)} 硬错误")
    print(f"拼版总览图已生成：{out_cs}")
    if hard_errors:
        for err in hard_errors:
            print(f"  [ERROR] {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
