#!/usr/bin/env python3
"""
Doubao Agent Skill Structure & Compliance Validator
===================================================
Usage:
    python3 scripts/quick_validate.py <skill_dir> [--new]
"""
import argparse
import re
import sys
from pathlib import Path

FORBIDDEN_TOKENS = [
    "execute_" + "bash",
    "google:" + "show_file",
    "get_skill_" + "resources",
    "view_" + "file",
    "lookup_" + "skills",
    "memory_" + "view",
    "memory_" + "save",
    "drive:" + "*",
    "sheets_agent:" + "call",
    "system:" + "google-sheets",
    "artifacts/" + "file_generation/",
    "[file-" + "tag:",
    "co-" + "load",
    "topics/" + "projects",
]


def parse_frontmatter(md_text: str):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", md_text, flags=re.DOTALL)
    if not m:
        return None, md_text
    fm_raw, body = m.group(1), m.group(2)
    fm = {}
    for line in fm_raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            return None, body
        k, v = line.split(":", 1)
        fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, body


def parse_simple_yaml(yaml_text: str) -> dict:
    data = {}
    cur_section = None
    for line in yaml_text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if not line.startswith(" ") and line.rstrip().endswith(":"):
            cur_section = line.rstrip()[:-1].strip()
            data[cur_section] = {}
        elif line.startswith("  ") and cur_section and ":" in line:
            k, v = line.strip().split(":", 1)
            data[cur_section][k.strip()] = v.strip().strip('"').strip("'")
    return data


def main():
    parser = argparse.ArgumentParser(description="Validate Doubao Agent Skill directory")
    parser.add_argument("skill_dir", help="Path to skill directory")
    parser.add_argument("--new", action="store_true", help="Run full strict new-spec checks")
    args = parser.parse_args()

    root = Path(args.skill_dir).resolve()
    errors = []

    if not root.is_dir():
        sys.exit(f"Skill directory not found: {root}")

    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        errors.append("Missing SKILL.md")
    else:
        raw = skill_md.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(raw)
        if fm is None:
            errors.append("SKILL.md missing valid YAML frontmatter")
        else:
            expected_keys = {"name", "display_name", "description"}
            if set(fm.keys()) != expected_keys:
                errors.append(f"SKILL.md frontmatter keys must be exactly {sorted(expected_keys)}, got {sorted(fm.keys())}")
            name = fm.get("name", "")
            disp = fm.get("display_name", "")
            desc = fm.get("description", "")
            if name != root.name:
                errors.append(f"Frontmatter name '{name}' != directory name '{root.name}'")
            if not re.match(r"^[a-z0-9-]+$", name):
                errors.append(f"Frontmatter name '{name}' is not hyphen-case")
            if not (200 <= len(desc) <= 300):
                errors.append(f"description length {len(desc)} not in 200..300 chars")
            if "<" in desc or ">" in desc:
                errors.append("description contains forbidden '<' or '>'")
            for kw in ("春风450MT", "CF400-8", "CF400-8A", "Ibex 450"):
                if kw not in desc:
                    errors.append(f"description missing required keyword '{kw}'")
            body_lines = body.strip().splitlines()
            if len(body_lines) > 500:
                errors.append(f"SKILL.md body has {len(body_lines)} lines (> 500)")
            h1 = next((ln[2:].strip() for ln in body_lines if ln.startswith("# ")), "")
            if h1 != disp:
                errors.append(f"SKILL.md H1 '{h1}' != display_name '{disp}'")

    for yname in ("doubao.yaml", "openai.yaml"):
        yp = root / "agents" / yname
        if not yp.exists():
            errors.append(f"Missing agents/{yname}")
        else:
            yd = parse_simple_yaml(yp.read_text(encoding="utf-8"))
            ydisp = yd.get("interface", {}).get("display_name", "")
            cn_chars = len(re.findall(r"[\u4e00-\u9fff]", ydisp))
            if not ydisp or not (4 <= len(ydisp) <= 10) or cn_chars < 4:
                errors.append(f"agents/{yname} interface.display_name '{ydisp}' must be 4~10 Chinese chars")

    for req_dir in ("assets/panels", "assets/diagrams", "references", "scripts"):
        if not (root / req_dir).is_dir():
            errors.append(f"Missing required directory {req_dir}")
    for req_file in (
        "assets/hotspots.json",
        "references/card-catalog.md",
        "references/coze-publish.md",
        "scripts/annotate_part.py",
        "scripts/render_all_cards.py",
        "scripts/service_log.py",
        "scripts/qa_cards.py",
    ):
        if not (root / req_file).exists():
            errors.append(f"Missing required file {req_file}")

    for p in root.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".yaml", ".yml", ".py", ".json", ".csv"):
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in FORBIDDEN_TOKENS:
                if tok in txt:
                    errors.append(f"Forbidden token '{tok}' found in {p.relative_to(root)}")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        sys.exit(1)

    print("Skill is valid!")


if __name__ == "__main__":
    main()
