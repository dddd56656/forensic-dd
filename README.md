# `forensic-dd` —— 高自由度极简 Token 企业法证尽调 Skill（v6.0 `Neon` 专研版）

一套面向高智力 AI Agent（`Neon` / `Carbon` / `Pro` 及同级模型）的**高自主度企业深度法证尽调开源技能包**。吸收浑水（Muddy Waters）/ 兴登堡（Hindenburg）卖空调查范式、`Evidence-Guided Debiasing`（`arXiv:2607.10411`）证据先行去谄媚机制与极简 XML 认知框架：

- **极致省 Token、零八股束缚**：单文件 `SKILL.md` 仅 ~2,000 Tokens（无臃肿 `references/` 填空手册），赋予模型 100% 自由的多跳侦查与叙事空间，拒绝千篇一律的模板复读与道德说教软化。
- **8 款现成开源工具直连（0 注册 / 0 API Key / 0 第三方托管）**：直接复用成熟开源库完成网页正文去噪、域名/IP 碰撞、财报拉取、Beneish M-Score 财务造假排雷、Benford's Law 数字操纵检验与国标 Mod-31 离线核验，绝不重复造轮子。

---

## 目录结构（纯 5 文件极简架构）

```text
.agents/skills/forensic-dd/
├── SKILL.md                        # 主技能规范（极简 XML 高自主度法证穿透协议）
├── README.md                       # 本说明文档
├── requirements.txt                # 本地零登录开源工具依赖清单
└── scripts/
    ├── verify_identifiers.py       # 纯标准库离线：国标 Mod-31 信用代码校验 + ICP 验真 + 软著泡沫率算账
    └── audit_report.py             # 纯标准库离线：真伪 URL + Mod-31 + CommonMark 加粗防破损门禁
```

---

## 快速安装

```bash
pip install -r .agents/skills/forensic-dd/requirements.txt
```

集成的本地免 Key 开源工具：
- `trafilatura`：网页正文极速去噪提取（剥离 HTML 导航/广告/JS，节省 70%–85% Token）；
- `python-whois` + `dnspython`：0 Token 秒查官网域名真实注册年份、A/MX 记录与多壳共用服务器 IP；
- `akshare`：免 Key 直拉 A 股/港股/新三板官方三大财务报表；
- `valueinvest` + `pybenford`：开源财务红旗排雷引擎（`AccountingRedFlagsEngine` / Beneish M-Score / F-Score）与本福特定律（Benford's Law）数字异常分布检验；
- `markitdown` + `ddgs`：政府补贴/招投标 PDF/DOCX/XLSX 附件解析与本地多引擎命令行补搜。

---

## 离线真伪与排版校验脚本

```bash
# 1. 校验 18 位统一社会信用代码（GB 32100-2015 Mod-31）、ICP 备案号与软著泡沫比
python .agents/skills/forensic-dd/scripts/verify_identifiers.py --uscc 91310117MA7ATDWL8H --icp "沪ICP备2021012364号" --est-year 2021 --patents 0 --copyrights 31

# 2. 成稿后事实真伪与 CommonMark 排版完整性门禁（PASS / EXIT=0 方可交付）
python .agents/skills/forensic-dd/scripts/audit_report.py "目标企业法证报告.md"
```
