#!/usr/bin/env python3
"""
CFMOTO 450MT Batch Card Renderer & card-catalog.md Generator
=============================================================
Reads `assets/hotspots.json` as the single source of truth, renders every
1080x1224 annotated card into `--out-dir`, and optionally regenerates
`references/card-catalog.md`.
"""
import argparse
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotate_part as ap  # noqa: E402


def slugify_cn(text: str) -> str:
    cleaned = re.sub(r"\[[^\]]*\]", "", text)
    cleaned = re.sub(r"\([^)]*\)|（[^）]*）", "", cleaned)
    cleaned = re.sub(r"[^\w\u4e00-\u9fff]+", "_", cleaned).strip("_")
    return cleaned[:28] or "部件标注图"


def group_hotspots_by_panel(db: dict) -> list:
    grouped = OrderedDict()
    for diag_id, diag_obj in db.get("diagrams", {}).items():
        subsystem_title = diag_obj.get("title", diag_id)
        for hs_key, hs_obj in diag_obj.get("hotspots", {}).items():
            pfile = hs_obj["panel_file"]
            if pfile not in grouped:
                grouped[pfile] = {
                    "diagram_id": diag_id,
                    "subsystem_title": subsystem_title,
                    "panel_file": pfile,
                    "panel_title": hs_obj.get("panel_title") or hs_obj.get("title", hs_key),
                    "hotspot_keys": [],
                    "hotspots": [],
                    "pages": [],
                }
            entry = grouped[pfile]
            entry["hotspot_keys"].append(hs_key)
            entry["hotspots"].append(dict(hs_obj))
            if hs_obj.get("page") and hs_obj["page"] not in entry["pages"]:
                entry["pages"].append(hs_obj["page"])
            if hs_obj.get("torque_page") and hs_obj["torque_page"] not in entry["pages"]:
                entry["pages"].append(hs_obj["torque_page"])
    cards = []
    for idx, (_, item) in enumerate(grouped.items(), start=1):
        cn_slug = slugify_cn(item["panel_title"])
        item["card_index"] = idx
        item["card_id"] = f"450MT_{idx:02d}"
        item["filename"] = f"450MT_{idx:02d}_{cn_slug}.jpg"
        cards.append(item)
    return cards


def generate_card_catalog(db: dict, cards: list, catalog_path: Path) -> None:
    lines = [
        "# 春风 CFMOTO 450MT 部位标注卡片目录 (`card-catalog.md`)",
        "",
        f"> 本文件由 `scripts/render_all_cards.py` 从 `assets/hotspots.json` (v{db.get('version', '?')}) 自动生成，严禁手动修改编号与热区键。",
        f"> 共 **{len(cards)} 张** `1080×1224` 固定画幅标注卡，覆盖 6 大子系统、{sum(len(c['hotspot_keys']) for c in cards)} 个已校准热区。",
        "",
        "| 编号 | 卡片标题 | 热区键 (`--parts`) | 源底图 | 说明书页码 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for c in cards:
        keys_str = "`, `".join(c["hotspot_keys"])
        pages_str = " / ".join(f"P.{p}" for p in c["pages"]) if c["pages"] else "-"
        lines.append(
            f"| `{c['card_id']}` | {c['panel_title']} | `{keys_str}` | `{Path(c['panel_file']).name}` | {pages_str} |"
        )
    lines.extend([
        "",
        "## 单卡详细文案与参数核对",
        "",
    ])
    for c in cards:
        lines.append(f"### {c['card_id']} {c['panel_title']}")
        lines.append(f"- **输出文件名**：`{c['filename']}`")
        lines.append(f"- **渲染命令**：`python3 scripts/annotate_part.py --parts {','.join(c['hotspot_keys'])} --out /tmp/{c['card_id']}.jpg`")
        for k, hs in zip(c["hotspot_keys"], c["hotspots"]):
            lines.append(f"- `{k}`：**{hs['title']}** — {hs['spec']}")
        lines.append("")
    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    catalog_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Render all 1080x1224 CFMOTO 450MT cards from hotspots.json")
    parser.add_argument(
        "--skill-root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to cfmoto-450mt-maintenance skill directory",
    )
    parser.add_argument("--out-dir", required=True, help="Output directory for rendered JPG cards")
    parser.add_argument(
        "--update-catalog",
        action="store_true",
        help="Regenerate references/card-catalog.md from hotspots.json",
    )
    args = parser.parse_args()

    skill_root = Path(args.skill_root).resolve()
    hs_path = skill_root / "assets" / "hotspots.json"
    db = json.loads(hs_path.read_text(encoding="utf-8"))
    sources_db = db.get("sources", {})
    cards = group_hotspots_by_panel(db)

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    ok_count = 0
    for c in cards:
        panel_path = skill_root / c["panel_file"]
        im = Image.open(panel_path).convert("RGB")
        wm, _, _ = ap.format_provenance(c["hotspots"], sources_db)
        card_im = ap.render_single_zoom_card(im, c["hotspots"], is_manual_panel=True, watermark=wm)
        out_path = out_dir / c["filename"]
        card_im.save(out_path, format="JPEG", quality=94, subsampling=0, optimize=True)
        if out_path.exists() and card_im.size == (1080, 1224):
            ok_count += 1

    if args.update_catalog:
        generate_card_catalog(db, cards, skill_root / "references" / "card-catalog.md")
        print(f"Updated references/card-catalog.md ({len(cards)} cards)")

    total = len(cards)
    print(f"渲染完成：{ok_count}/{total} 张成功 -> {out_dir}")
    if ok_count != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
