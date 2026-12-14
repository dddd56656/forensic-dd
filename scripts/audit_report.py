#!/usr/bin/env python3
"""
Automated Forensic Due Diligence Report Linter & Anti-Inflation Gate.
Zero external dependencies (Python 3.8+ stdlib only).

Enforces 7 deterministic quality gates on a generated CNBlogs forensic DD Markdown report:
  Gate 1: Zero truncated bare root-domain fake URLs (e.g., https://qcc.com)
  Gate 2: Minimum >= 10 distinct real non-root evidence URLs
  Gate 3: Zero banned RLHF fluff / sycophancy phrases
  Gate 4: GB 32100-2015 Mod-31 checksum check on EVERY 18-char USCC in the report
  Gate 5: Mandatory 7-module CNBlogs structure + disambiguation + Unit Economics + >=3000 chars
  Gate 6: Zero leaked prompt placeholders (SEED_1, <全称>, etc.)
  Gate 7: 4-dimension score extraction & anti-inflation alarm
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from verify_identifiers import verify_uscc

BANNED_FLUFF = [
    "总体合规良好",
    "属于行业常规现象",
    "主要是常规劳资与合同纠纷",
    "主要是常规劳资",
    "具备一定技术实力",
    "具备一定积累",
    "表现稳健",
    "整体稳健",
    "正常经营波动",
    "根正苗红",
    "可放心合作",
    "优质的职业发展平台",
    "建议结合自身情况综合考量",
    "多业态拼盘底色",
    "存在结构性隐患",
    "反映出一定的",
    "不构成法律意见",
    "具体以司法机关最终认定为准",
    "建议企业完善内控",
    "有待进一步观察",
]

PLACEHOLDER_LEAKS = [
    "SEED_1",
    "SEED_2",
    "SEED_3",
    "SEED_4",
    "SEED_5",
    "<全称>",
    "<目标企业全称>",
    "<极具穿透力的核心定性标题>",
]

REQUIRED_SECTIONS = [
    ("标题", r"^#\s+【法证尽调】"),
    ("四维仪表盘", r"四维量化评级仪表盘"),
    ("导语段", r"^##\s+导语段"),
    ("主体消歧声明", r"消歧"),
    ("核心硬事实", r"^###?\s+一、"),
    ("技术审查", r"^###?\s+二、"),
    ("法证与商业审查", r"^###?\s+三、"),
    ("核心法证拷问/动机与利益链", r"(核心法证拷问|利益链|制度套利|寻租|一鱼[二三多]吃)"),
    ("刑责红线与破产引爆点", r"(刑法|公司法|逃税|虚开|诈骗|法人人格否认|加速到期|滞纳金|破产|追缴)"),
    ("全员实名责任穿透/监管移交", r"(责任穿透|洗不干净|挂名法人|事实董事|连带.*责任|移交清单|稽查局)"),
    ("回本账本/Unit Economics", r"(Unit Economics|回本|盈利账本|算账)"),
    ("评分矩阵", r"^###?\s+四、"),
    ("最终判断", r"^###?\s+.*最终判断"),
]

# Matches 18-char Chinese enterprise USCCs starting with 91/92/93
USCC_REGEX = re.compile(r"\b(9[123][0-9]{6}[0-9A-HJ-NPQRTUWXY]{10})\b")
MD_LINK_REGEX = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def audit_markdown(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    errors = []
    warnings = []

    # Gate 1 & Gate 2: URL audit
    links = MD_LINK_REGEX.findall(text)
    bare_root_links = []
    real_urls = set()
    for label, url in links:
        parsed = urlparse(url)
        path_part = (parsed.path or "").strip("/")
        if not path_part and not parsed.query:
            bare_root_links.append(f"[{label}]({url})")
        else:
            real_urls.add(url)

    if bare_root_links:
        errors.append(
            f"GATE1_FAKE_ROOT_URLS: 检测到 {len(bare_root_links)} 条截断裸根域名假链接（严禁缩写主页域名）: {bare_root_links[:5]}"
        )
    if len(real_urls) < 10:
        errors.append(
            f"GATE2_LOW_EVIDENCE_URLS: 独立真实完整 URL 仅 {len(real_urls)} 条（硬底线 >= 10 条）"
        )

    # Gate 3: Banned fluff scanner
    found_fluff = [phrase for phrase in BANNED_FLUFF if phrase in text]
    if found_fluff:
        errors.append(f"GATE3_BANNED_FLUFF: 检测到禁用和稀泥/吹捧词: {found_fluff}")

    # Gate 4: USCC checksum validation
    usccs = sorted(set(USCC_REGEX.findall(text)))
    uscc_results = []
    for code in usccs:
        chk = verify_uscc(code)
        uscc_results.append(chk)
        if not chk["valid_checksum"]:
            errors.append(
                f"GATE4_INVALID_USCC: 报告中信用代码 '{code}' 未通过 GB 32100-2015 Mod-31 校验（理论校验位 '{chk['expected_check_char']}'）——高度疑似模型幻觉！"
            )

    # Gate 5: Structure & length check
    missing_sections = []
    for name, pat in REQUIRED_SECTIONS:
        if not re.search(pat, text, flags=re.MULTILINE):
            missing_sections.append(name)
    if missing_sections:
        errors.append(f"GATE5_MISSING_SECTIONS: 缺少必要报告模块: {missing_sections}")

    char_count = len(re.sub(r"\s+", "", text))
    if char_count < 3000:
        errors.append(f"GATE5_TOO_SHORT: 正文非空字符数仅 {char_count}（硬底线 >= 3000 字）")

    # Gate 6: Placeholder leak check
    leaked = [p for p in PLACEHOLDER_LEAKS if p in text]
    if leaked:
        errors.append(f"GATE6_PLACEHOLDER_LEAK: 检测到未替换模板占位符: {leaked}")

    # Gate 7: Score extraction & inflation alarm
    score_patterns = {
        "资本投资推荐率": r"资本投资推荐率[^\n|]*\|\s*[*`]*(\d+(?:\.\d+)?)%",
        "底层科技贡献率": r"底层科技贡献率[^\n|]*\|\s*[*`]*(\d+(?:\.\d+)?)%",
        "真实社会贡献率": r"真实社会贡献率[^\n|]*\|\s*[*`]*(\d+(?:\.\d+)?)%",
        "企业独立存在价值率": r"企业独立存在价值率[^\n|]*\|\s*[*`]*(\d+(?:\.\d+)?)%",
    }
    scores = {}
    for k, pat in score_patterns.items():
        m = re.search(pat, text)
        if m:
            scores[k] = float(m.group(1))

    if len(scores) < 4:
        warnings.append(f"GATE7_SCORE_PARSE_INCOMPLETE: 仅解析到 {len(scores)}/4 个维度评分: {scores}")
    else:
        if scores["资本投资推荐率"] > 0:
            warnings.append(f"INFLATION_ALARM: 资本投资推荐率={scores['资本投资推荐率']}% (>0%)，请确认是否触发一票否决或违背单体隔离铁律！")
        if scores["底层科技贡献率"] > 10:
            warnings.append(f"INFLATION_ALARM: 底层科技贡献率={scores['底层科技贡献率']}% (>10%)，请核查是否误把母公司全球专利算给本地子公司！")
        if scores["真实社会贡献率"] > 25:
            warnings.append(f"INFLATION_ALARM: 真实社会贡献率={scores['真实社会贡献率']}% (>25%)，请核查是否遗漏负外部性扣减！")
        if scores["企业独立存在价值率"] > 10:
            warnings.append(f"INFLATION_ALARM: 企业独立存在价值率={scores['企业独立存在价值率']}% (>10%)，请核查72小时可替代性压力测试！")

    return {
        "file": str(path),
        "status": "PASS" if not errors else "FAIL",
        "char_count": char_count,
        "real_url_count": len(real_urls),
        "bare_root_url_count": len(bare_root_links),
        "usccs_verified": [
            {"uscc": r["uscc"], "valid_checksum": r["valid_checksum"], "region": r["region"]}
            for r in uscc_results
        ],
        "scores": scores,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python audit_report.py <path_to_report.md>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    report = audit_markdown(path)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
