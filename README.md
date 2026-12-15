# 春风450MT维保（`cfmoto-450mt-maintenance`）

专为 **春风 CFMOTO 450MT（`CF400-8` / `CF400-8A` / `Ibex 450`）** 打造的车边分步维保领航 Agent Skill 维护仓库。

**仓库根目录即标准 Skill 目录**（直接包含 `SKILL.md`、`agents/doubao.yaml`、`agents/openai.yaml`、`assets/`、`references/` 与 `scripts/`），豆包、元宝、Claude、ChatGPT / Codex、Cursor 等支持 Agent Skill 的客户端可直接导入或克隆到技能目录使用，后续 `git pull` 即可无损升级。

## 一句话安装（复制发给 豆包 / 元宝 / Claude / ChatGPT）

- **中文安装提示词**：

```text
请帮我从 GitHub 仓库 https://github.com/LeeHoo29/cfmoto-450mt-maintenance 安装「春风450MT维保」技能（仓库根目录即为 cfmoto-450mt-maintenance 技能目录，可直接 git clone 到本地 skills 目录或执行仓库内的 install.sh）。
```

- **English Install Prompt**:

```text
Please install the "cfmoto-450mt-maintenance" skill from https://github.com/LeeHoo29/cfmoto-450mt-maintenance (the repository root is the skill directory itself; clone it directly into my local skills directory or run install.sh).
```

### 一句话更新（维护升级后同步最新坐标与扭矩库）

- **中文**：`请帮我将本地的 cfmoto-450mt-maintenance 技能更新到 https://github.com/LeeHoo29/cfmoto-450mt-maintenance 的最新版本。`
- **English**：`Please update my local cfmoto-450mt-maintenance skill to the latest version from https://github.com/LeeHoo29/cfmoto-450mt-maintenance.`

<details>
<summary>终端命令行安装 / 更新（macOS / Linux）</summary>

```bash
curl -fsSL https://raw.githubusercontent.com/LeeHoo29/cfmoto-450mt-maintenance/main/install.sh | bash
```

或直接克隆到豆包技能目录：

```bash
git clone https://github.com/LeeHoo29/cfmoto-450mt-maintenance.git ~/Doubao/skills/cfmoto-450mt-maintenance
```

</details>

## 仓库目录结构

```text
cfmoto-450mt-maintenance/
├── SKILL.md                      # 技能主入口（车边单步单图领航 + 本地台账 + 高频速查）
├── agents/
│   ├── doubao.yaml               # 豆包技能面板配置（显示名：春风450MT维保）
│   └── openai.yaml               # 通用 Agent 技能面板配置
├── assets/
│   ├── hotspots.json             # 唯一坐标/文案/页码数据源（33 张卡 / 45 个热区 + changelog）
│   ├── panels/*.jpg              # 37 张 6.0x 原厂微距母图（不存易过期的预渲染成品图）
│   └── diagrams/*.png            # 7 张整车与子系统多视图总览图
├── references/
│   ├── specs-and-torques.md      # 整车参数、油液容量、磨损极限与全车螺栓扭矩表
│   ├── maintenance-schedule-and-procedures.md
│   ├── parts-troubleshooting-and-sources.md
│   ├── visual-component-locations.md
│   ├── card-catalog.md           # 由脚本从 hotspots.json 自动生成的 33 张卡目录
│   └── coze-publish.md           # 手机豆包 App / 扣子（Coze）发布指南
└── scripts/
    ├── annotate_part.py          # 单步 1080×1224 红圈标注渲染与实车照片 1200px 网格标定
    ├── render_all_cards.py       # 批量渲染全部卡片并同步生成 references/card-catalog.md
    ├── service_log.py            # 本地 UTF-8-SIG 维保台账（~/Doubao/450MT/维保台账.csv）
    ├── qa_cards.py               # 坐标越界、字数上限、圆圈重叠质检与拼版总览图生成
    ├── quick_validate.py         # 豆包 Agent Skill 结构与纯净度校验
    └── export_coze_pack.py       # 按需一键编译手机豆包 / 扣子（Coze）发布包
```

## 维护与改图自检流程

每次修改 `assets/hotspots.json` 或新增 `assets/panels/` 实拍底图后，先在 `hotspots.json` 的 `changelog` 记录版本号与改动原因，再在仓库根目录依次执行三步自检（全部通过后再提交推送）：

```bash
# 1. 坐标边界、字数与防重叠质检（必须 0 硬错误）
python3 scripts/qa_cards.py --contact-sheet /tmp/qa.jpg

# 2. 全量渲染测试并自动更新 references/card-catalog.md（必须 N/N 张成功）
python3 scripts/render_all_cards.py --out-dir /tmp/cards --update-catalog

# 3. 技能规范与纯净度校验（必须输出 Skill is valid!）
python3 scripts/quick_validate.py . --new
```

如需导出供**手机豆包 App / 扣子（Coze）**使用的图文知识库与提示词包，按需运行：

```bash
python3 scripts/export_coze_pack.py --out-dir /tmp/01_扣子发布包
```
