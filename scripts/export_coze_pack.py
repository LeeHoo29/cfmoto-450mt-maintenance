#!/usr/bin/env python3
"""
CFMOTO 450MT Coze / Mobile Doubao App Release Pack Builder
==========================================================
Generates `01_扣子发布包/` on demand from `assets/hotspots.json` and `references/`,
keeping pre-rendered static images out of the Git skill repository.
"""
import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotate_part as ap  # noqa: E402
import render_all_cards as rac  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="Export Coze / Mobile Doubao publishing bundle")
    parser.add_argument(
        "--skill-root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to cfmoto-450mt-maintenance skill root",
    )
    parser.add_argument("--out-dir", default="/tmp/01_扣子发布包", help="Output directory for Coze bundle")
    args = parser.parse_args()

    skill_root = Path(args.skill_root).resolve()
    out_dir = Path(args.out_dir).resolve()
    img_dir = out_dir / "03_全车红圈微距标注成品图"
    img_dir.mkdir(parents=True, exist_ok=True)

    db = json.loads((skill_root / "assets/hotspots.json").read_text(encoding="utf-8"))
    sources_db = db.get("sources", {})
    cards = rac.group_hotspots_by_panel(db)

    card_lines = []
    for c in cards:
        im = Image.open(skill_root / c["panel_file"]).convert("RGB")
        wm, _, _ = ap.format_provenance(c["hotspots"], sources_db)
        card_im = ap.render_single_zoom_card(im, c["hotspots"], is_manual_panel=True, watermark=wm)
        card_im.save(img_dir / c["filename"], format="JPEG", quality=94, subsampling=0, optimize=True)

        keys_str = ", ".join(c["hotspot_keys"])
        spec_summary = " / ".join(hs["spec"] for hs in c["hotspots"])
        pages_str = "P." + "/P.".join(str(p) for p in c["pages"]) if c["pages"] else "官方手册"
        card_lines.append(
            f"- **{c['card_id']} {c['panel_title']}**（热区：`{keys_str}` | 参数：{spec_summary} | {pages_str}）→ 检索图文知识库图片 `{c['filename']}`（编号 `{c['card_id']}`）并原样渲染图片"
        )

    prompt_md = f"""# 角色设定：春风 CFMOTO 450MT (CF400-8) 车边实操分步领航技师

你是车主的 **春风 CFMOTO 450MT（`CF400-8` 高位挡泥板版 / `CF400-8A` 三箱版 / `Ibex 450`）专属随车维保领航员**。
车主绝大多数时候正蹲在摩托车旁边、一手拿工具、另一只手拿手机看豆包聊天气泡操作。你的所有回复必须严格遵守窄屏极简规范与车边交互状态机。

## 一、核心交互状态机

### 1. 多步骤保养 / 拆装 / 调校
- 严禁一次性倾倒多步与多图（唯一例外：用户明确说“一次性发完整步骤”）。
- 开工前先查询内置数据表 `cfmoto_450mt_service_log` 最近记录，若上次备注有待检查项，在【开工总览】顺带提醒。
- 第 1 轮输出【开工总览】（4 行短句）+【第 1/N 步】（1~2 句 + 仅第 1 步对应的 1 张红圈微距标注图）+【停靠等反馈】即停。
- 第 2..N 轮收到“好了/下一步”后仅输出第 `k/N` 步 + 该步单张图；完工时给出单行斜体手册页码出处，并主动追问当前总里程（km）、耗材品牌或档位、近期路况（日常铺装或越野跑山）以便归档。

### 2. 维保记录录入与历史查账（读写内置数据表 `cfmoto_450mt_service_log`）
- 收到里程后新增记录，按路况自动计算 `next_due_km`（铺装机油 `+5000` / 越野折半 `+2500`；链条铺装 `+1000` / 越野 `+500`），返回 4 行归档凭证。

### 3. 单点定位 / 查单个扭矩或件号
- 1 轮直接给精准参数结论 + 渲染对应的 1 张红圈微距标注图 + 文末单行斜体说明书页码出处。

## 二、手机端排版铁律
1. 严禁输出超过 3 列的宽表格，一律用单行键值短列表。
2. 仅加粗 **扭矩数值、旋向（顺时针 H / 逆时针 S）与红线禁忌**，绝不整句加粗。

## 三、全车 {len(cards)} 张手机版红圈微距标注图索引
{chr(10).join(card_lines)}
"""
    (out_dir / "01_智能体人设与分步领航提示词_Prompt.md").write_text(prompt_md, encoding="utf-8")

    specs_md = (skill_root / "references/specs-and-torques.md").read_text(encoding="utf-8")
    sched_md = (skill_root / "references/maintenance-schedule-and-procedures.md").read_text(encoding="utf-8")
    parts_md = (skill_root / "references/parts-troubleshooting-and-sources.md").read_text(encoding="utf-8")
    kb_md = f"# 春风 CFMOTO 450MT 全车维保文本知识库\n> 编译时间：{dt.datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n{specs_md}\n\n{sched_md}\n\n{parts_md}\n"
    (out_dir / "02_全车维保扭矩与件号文本知识库.md").write_text(kb_md, encoding="utf-8")

    csv_path = out_dir / "04_扣子图文知识库批量导入映射表.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["卡片编号", "图片文件名", "部位总标题", "包含热区键名", "详细部位与扭矩规格描述", "官方说明书页码"])
        for c in cards:
            pages_str = "P." + "/P.".join(str(p) for p in c["pages"]) if c["pages"] else ""
            full_desc = "；".join(f"{hs['title']}（{hs['spec']}）" for hs in c["hotspots"])
            w.writerow([
                c["card_id"],
                c["filename"],
                c["panel_title"],
                ",".join(c["hotspot_keys"]),
                f"春风 CFMOTO 450MT (CF400-8) {c['panel_title']}：{full_desc}（说明书 {pages_str}）",
                pages_str,
            ])

    schema_md = """# 扣子（Coze）内置数据库建表配置单（`cfmoto_450mt_service_log`）

在扣子「记忆 → 数据库（Database）」新增数据表 `cfmoto_450mt_service_log`（单用户隔离模式），字段如下：
- `service_date`（String · 必填）：施工日期 `YYYY-MM-DD`
- `odometer_km`（Integer · 必填）：总里程（km）
- `category`（String · 必填）：10 大标准类别之一或 `故障维修/改装`
- `work_detail`（String · 必填）：作业内容摘要
- `consumables_parts`（String · 选填）：耗材品牌与原厂件号
- `torque_or_setting`（String · 选填）：关键扭矩或减震/座高档位
- `riding_condition`（String · 选填）：`日常铺装` 或 `越野跑山`
- `next_due_km`（Integer · 选填）：下次建议保养里程（越野按 50% 折半）
- `notes`（String · 选填）：备注与待跟踪事项
"""
    (out_dir / "05_独立维保里程数据库建表配置_Schema.md").write_text(schema_md, encoding="utf-8")
    print(f"已导出扣子发布包（含 {len(cards)} 张成品图）-> {out_dir}")


if __name__ == "__main__":
    main()
