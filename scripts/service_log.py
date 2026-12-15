#!/usr/bin/env python3
"""
CFMOTO 450MT Local CSV Service Ledger Manager
=============================================
Default CSV path: ~/Doubao/450MT/维保台账.csv (UTF-8-SIG)
Columns:
  日期,总里程km,类别,作业内容,耗材件号,关键扭矩或档位,路况,下次建议里程km,备注
"""
import argparse
import csv
import datetime as dt
import os
import sys
from pathlib import Path

DEFAULT_CSV = os.path.expanduser("~/Doubao/450MT/维保台账.csv")

COLUMNS = [
    "日期",
    "总里程km",
    "类别",
    "作业内容",
    "耗材件号",
    "关键扭矩或档位",
    "路况",
    "下次建议里程km",
    "备注",
]

STANDARD_CATEGORIES = [
    "机油+机滤",
    "链条清洁润滑与摆幅调节",
    "空滤芯与排污管",
    "火花塞检查与更换",
    "刹车片与DOT4制动液",
    "冷却液检查与更换",
    "离合/油门/换挡行程与拉线",
    "KYB前后减震设定与油封保养",
    "全车关键底盘螺栓复紧",
    "冷车气门间隙检查",
    "故障维修/改装",
]

# Standard paved-road intervals (km); off-road / severe use halves (50%) automatically.
BASE_INTERVALS_KM = {
    "机油+机滤": 5000,
    "链条清洁润滑与摆幅调节": 1000,
    "空滤芯与排污管": 5000,
    "火花塞检查与更换": 10000,
    "刹车片与DOT4制动液": 10000,
    "冷却液检查与更换": 35000,
    "离合/油门/换挡行程与拉线": 5000,
    "KYB前后减震设定与油封保养": 10000,
    "全车关键底盘螺栓复紧": 10000,
    "冷车气门间隙检查": 40000,
    "故障维修/改装": 0,
}


def is_offroad(condition: str) -> bool:
    kw = ("越野", "跑山", "泥", "涉水", "沙", "土路", "非铺装", "恶劣")
    return any(k in condition for k in kw)


def calc_next_due(odo_km: int, category: str, condition: str) -> str:
    base = BASE_INTERVALS_KM.get(category, 0)
    if base <= 0:
        return ""
    step = base // 2 if is_offroad(condition) else base
    return str(odo_km + step)


def ensure_csv(csv_path: Path) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    if not csv_path.exists():
        with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(COLUMNS)


def read_rows(csv_path: Path) -> list:
    ensure_csv(csv_path)
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def cmd_init(args):
    p = Path(os.path.expanduser(args.csv))
    ensure_csv(p)
    print(f"台账就绪: {p}")


def cmd_add(args):
    if args.category not in STANDARD_CATEGORIES:
        sys.exit(f"无效类别 '{args.category}'，可选: {', '.join(STANDARD_CATEGORIES)}")
    p = Path(os.path.expanduser(args.csv))
    ensure_csv(p)
    date_str = args.date or dt.date.today().strftime("%Y-%m-%d")
    next_due = str(args.next_due) if args.next_due is not None else calc_next_due(args.odo, args.category, args.condition)
    row = [
        date_str,
        str(args.odo),
        args.category,
        args.work,
        args.parts,
        args.torque,
        args.condition,
        next_due,
        args.notes,
    ]
    with p.open("a", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)
    print(f"已写入台账: {p}")
    print(f"- 日期: {date_str} | 总里程: {args.odo} km | 类别: {args.category}")
    print(f"- 作业: {args.work} | 路况: {args.condition} | 下次建议: {next_due or '按需'} km")


def cmd_list(args):
    p = Path(os.path.expanduser(args.csv))
    rows = read_rows(p)
    if args.category:
        rows = [r for r in rows if r.get("类别") == args.category]
    if not rows:
        print("当前暂无维保记录。")
        return
    recent = rows[-args.limit:] if args.limit > 0 else rows
    for r in reversed(recent):
        print(
            f"[{r.get('日期')}] {r.get('总里程km')} km | {r.get('类别')} | {r.get('作业内容')}"
            + (f" | 耗材:{r.get('耗材件号')}" if r.get("耗材件号") else "")
            + (f" | 扭矩/档位:{r.get('关键扭矩或档位')}" if r.get("关键扭矩或档位") else "")
            + (f" | 下次:{r.get('下次建议里程km')} km" if r.get("下次建议里程km") else "")
            + (f" | 备注:{r.get('备注')}" if r.get("备注") else "")
        )


def cmd_due(args):
    p = Path(os.path.expanduser(args.csv))
    rows = read_rows(p)
    latest_by_cat = {}
    for r in rows:
        cat = r.get("类别", "")
        if cat:
            latest_by_cat[cat] = r
    if not latest_by_cat:
        print(f"暂无历史记录；若当前里程为 {args.odo} km，建议按官方周期对照 1000 / 5000 / 10000 km 节点核查。")
        return
    print(f"=== 当前里程 {args.odo} km 到期检查 ===")
    for cat, r in latest_by_cat.items():
        nd = r.get("下次建议里程km", "").strip()
        if nd.isdigit():
            diff = int(nd) - args.odo
            status = f"已超期 {-diff} km" if diff < 0 else (f"临近到期(余 {diff} km)" if diff <= 500 else f"余 {diff} km")
            print(f"- {cat}: 上次 {r.get('总里程km')} km -> 下次 {nd} km（{status}）")


def main():
    parser = argparse.ArgumentParser(description="CFMOTO 450MT Local CSV Service Ledger")
    parser.add_argument("--csv", default=DEFAULT_CSV, help=f"CSV file path (default: {DEFAULT_CSV})")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize CSV file if missing")
    p_init.set_defaults(func=cmd_init)

    p_add = sub.add_parser("add", help="Append one service record")
    p_add.add_argument("--date", default="", help="YYYY-MM-DD (default today)")
    p_add.add_argument("--odo", type=int, required=True, help="Current odometer in km")
    p_add.add_argument("--category", required=True, help="One of 10 standard categories or 故障维修/改装")
    p_add.add_argument("--work", required=True, help="Work summary")
    p_add.add_argument("--parts", default="", help="Consumables & OEM part numbers")
    p_add.add_argument("--torque", default="", help="Key torque or suspension/seat setting")
    p_add.add_argument("--condition", default="日常铺装", help="日常铺装 or 越野跑山")
    p_add.add_argument("--next-due", type=int, default=None, help="Override next due km")
    p_add.add_argument("--notes", default="", help="Notes / follow-up items")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List service history")
    p_list.add_argument("--category", default="", help="Filter by category")
    p_list.add_argument("--limit", type=int, default=10, help="Max recent rows (0 = all)")
    p_list.set_defaults(func=cmd_list)

    p_due = sub.add_parser("due", help="Check upcoming due items at current odometer")
    p_due.add_argument("--odo", type=int, required=True, help="Current odometer in km")
    p_due.set_defaults(func=cmd_due)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
