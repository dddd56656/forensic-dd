# `forensic-dd` —— 跨模型反虚高企业法证尽调 Skill

一套面向 AI Agent（Antigravity / 兼容 Agent Skills 规范客户端）的**企业深度法证尽调开源技能包**。通过**“6 轮链式二阶追击 + 零基加分硬上限 + 单体隔离铁律 + Python 确定性代码质检门禁 + 高智商自主权（保底不封顶）”**，让低价轻量模型（`flash` 及以上）稳定输出媲美顶级旗舰模型的深度穿透报告，同时释放高智商模型的自由侦查上限。

- **零第三方付费 API**：不需要注册、不需要登录、不需要任何商业搜索/企信付费 Key、不托管在任何第三方服务器。
- **核心脚本纯离线零依赖**：`verify_identifiers.py` 与 `audit_report.py` 基于 Python 3.8+ 标准库编写，直接离线运行。

---

## 目录结构

```text
.agents/skills/forensic-dd/
├── SKILL.md                        # 主技能规范（5 阶段流水线 + 保底不封顶协议）
├── README.md                       # 本说明文档
├── requirements.txt                # 本地零登录开源增强工具依赖（akshare / ddgs / markitdown）
├── references/
│   ├── search_playbooks.md         # 6 轮 24–36 次链式二阶追击布尔检索剧本
│   └── scoring_rubric.md           # 零基打分、外企/央企单体隔离铁律与硬上限表
└── scripts/
    ├── verify_identifiers.py       # 纯离线：国标 Mod-31 信用代码校验 + ICP 验真 + 软著注水率算账
    └── audit_report.py             # 纯离线：7 道自动报告质检与防膨胀硬门禁（不过关返回 EXIT=1）
```

---

## 快速安装（开箱即用）

1. **安装 Skill**：
   - 项目级使用：直接将本目录置于仓库 `.agents/skills/forensic-dd/`（已随本分支就绪）；
   - 全局复用：将本目录复制到 `~/.gemini/skills/forensic-dd/` 即可在所有项目自动生效。
2. **一键安装本地零登录开源增强工具（Python 3.10+）**：
   ```bash
   pip install -r .agents/skills/forensic-dd/requirements.txt
   ```
   - `akshare`：本地免 Key 拉取 A 股/港股/新三板三大财务报表与公告；
   - `ddgs`：本地免 Key 多引擎命令行补搜（`ddgs text -k "<关键词>" -m 10`）；
   - `markitdown`：微软开源本地 PDF/DOCX/XLSX/HTML 转 Markdown 工具。

---

## 本地校验脚本独立用法

```bash
# 1. 写稿前：校验 18 位统一社会信用代码（GB 32100-2015 Mod-31）、ICP 备案格式与软著注水率
python .agents/skills/forensic-dd/scripts/verify_identifiers.py \
  --uscc 913100007030094231 \
  --icp "苏ICP备18040086号-1" \
  --est-year 2000 \
  --patents 1 \
  --copyrights 164

# 2. 写稿后：对生成的 Markdown 报告跑 7 道自动质检门禁（返回 PASS / EXIT=0 方可交付）
python .agents/skills/forensic-dd/scripts/audit_report.py "你的企业报告.md"
```

---

## 推荐模型档位（实测基线）

- **最低性价比推荐**：`flash` 及以上档位（实测在 6 轮链式追击 + 代码门禁约束下，可稳定实现 0 幻觉、30+ 条完整 URL 与高密度穿透）。
- **旗舰/高智商模型**：自动激活 `SKILL.md` 中的**“保底不封顶”自主权协议**，可自由加开第 7–10 轮非典型深挖并在一手硬证充分时行使强证据豁免权。
- **不推荐**：极轻量 `flash_lite` 档位（实测在多跳引用负载下仍会编造信用代码并输出截断假链接）。
