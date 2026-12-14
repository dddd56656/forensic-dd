#!/usr/bin/env python3
"""
Deterministic Forensic Identifier & Bubble Verifier for Chinese Corporate DD.
Zero external dependencies (Python 3.8+ stdlib only).

Capabilities:
  1. GB 32100-2015 Mod-31 checksum verification + province/city decoder for
     18-character Unified Social Credit Codes (USCC / 统一社会信用代码).
  2. MIIT ICP filing format validator (8-digit pre-2019 legacy vs 10-digit
     post-2019 format; catches 9-digit forged ICP strings & predated years).
  3. Patent-to-Software-Copyright bubble ratio & website IP inflation calculator.
"""

import argparse
import json
import re
import sys

USCC_CHARSET = "0123456789ABCDEFGHJKLMNPQRTUWXY"
USCC_WEIGHTS = [1, 3, 9, 27, 19, 26, 16, 17, 20, 29, 25, 13, 8, 24, 10, 30, 28]

PROVINCE_PREFIX = {
    "11": "北京市", "12": "天津市", "13": "河北省", "14": "山西省", "15": "内蒙古自治区",
    "21": "辽宁省", "22": "吉林省", "23": "黑龙江省", "31": "上海市", "32": "江苏省",
    "33": "浙江省", "34": "安徽省", "35": "福建省", "36": "江西省", "37": "山东省",
    "41": "河南省", "42": "湖北省", "43": "湖南省", "44": "广东省", "45": "广西壮族自治区",
    "46": "海南省", "50": "重庆市", "51": "四川省", "52": "贵州省", "53": "云南省",
    "54": "西藏自治区", "61": "陕西省", "62": "甘肃省", "63": "青海省", "64": "宁夏回族自治区",
    "65": "新疆维吾尔自治区",
}

CITY_PREFIX = {
    "3100": "上海市", "3101": "上海市", "1101": "北京市", "4401": "广东省广州市",
    "4403": "广东省深圳市", "4419": "广东省东莞市", "3301": "浙江省杭州市",
    "4201": "湖北省武汉市", "4301": "湖南省长沙市", "5001": "重庆市",
    "3201": "江苏省南京市", "3205": "江苏省苏州市", "3609": "江西省宜春市",
    "5400": "西藏拉萨市",
}


def verify_uscc(code: str) -> dict:
    code = code.strip().upper()
    result = {
        "uscc": code,
        "valid_format": False,
        "valid_checksum": False,
        "expected_check_char": None,
        "region": "未知",
        "flags": [],
    }
    if len(code) != 18:
        result["flags"].append(f"INVALID_LENGTH: 长度为 {len(code)}（标准必须为 18 位）")
        return result
    if any(ch not in USCC_CHARSET for ch in code):
        result["flags"].append("INVALID_CHARSET: 包含 GB 32100-2015 禁用字符（如 I/O/S/V/Z）")
        return result

    result["valid_format"] = True
    total = sum(USCC_CHARSET.index(code[i]) * USCC_WEIGHTS[i] for i in range(17))
    rem = 31 - (total % 31)
    if rem == 31:
        rem = 0
    expected = USCC_CHARSET[rem]
    result["expected_check_char"] = expected
    result["valid_checksum"] = (code[17] == expected)

    city_code = code[2:6]
    prov_code = code[2:4]
    result["region"] = CITY_PREFIX.get(city_code, PROVINCE_PREFIX.get(prov_code, f"未知行政区({code[2:8]})"))

    if not result["valid_checksum"]:
        result["flags"].append(
            f"CHECKSUM_FAIL: 第18位校验码错误（实填 '{code[17]}'，GB 32100-2015 理论值应为 '{expected}'）——高度疑似模型幻觉编造或转录错误！"
        )
    return result


def verify_icp(icp: str, est_year: int | None = None) -> dict:
    icp = icp.strip()
    result = {
        "icp": icp,
        "valid_format": False,
        "province_short": None,
        "digits": None,
        "icp_year": None,
        "flags": [],
    }
    m = re.match(r"^([\u4e00-\u9fff])ICP备(\d+)号(?:-\d+)?$", icp)
    if not m:
        result["flags"].append("INVALID_ICP_PATTERN: 不符合工信部 '[省简称]ICP备[数字]号' 基本格式")
        return result

    prov, digits = m.group(1), m.group(2)
    result["province_short"] = prov
    result["digits"] = digits

    if len(digits) == 8:
        yy = int(digits[:2])
        icp_year = 2000 + yy if yy < 50 else 1900 + yy
        result["icp_year"] = icp_year
        if icp_year > 2020:
            result["flags"].append(f"SUSPICIOUS_LEGACY_8DIGIT: 2020年后工信部已切换为10位号段，8位号段推算年份 {icp_year} 异常")
        else:
            result["valid_format"] = True
    elif len(digits) == 10:
        yyyy = int(digits[:4])
        result["icp_year"] = yyyy
        if 2018 <= yyyy <= 2030:
            result["valid_format"] = True
        else:
            result["flags"].append(f"INVALID_10DIGIT_YEAR: 10位号段前4位年份 {yyyy} 异常")
    else:
        result["flags"].append(
            f"FORGED_ICP_LENGTH: 数字部分长度为 {len(digits)} 位（工信部历史仅有 8 位旧制与 10 位新制，绝无 {len(digits)} 位号段！）——高度疑似伪造假ICP备案号！"
        )

    if est_year is not None and result["icp_year"] is not None:
        if result["icp_year"] < est_year:
            result["flags"].append(
                f"PREDATED_ICP: ICP号段年份 ({result['icp_year']}) 早于公司成立年份 ({est_year})——疑似跨主体借壳/伪造备案号！"
            )
    return result


def analyze_ip_bubble(patents: int, copyrights: int, claimed_total: int | None = None) -> dict:
    actual_total = patents + copyrights
    ratio = None if patents == 0 else round(copyrights / patents, 2)
    flags = []
    tech_cap = "需结合底层原创专利实质核验"

    if patents == 0 and copyrights == 0:
        tech_cap = "0% – 1%（零知识产权裸奔）"
        flags.append("ZERO_IP: 专利与软著均为 0")
    elif patents <= 3 and copyrights >= 20:
        ratio_str = f"{copyrights}:0（无限大）" if patents == 0 else f"{ratio}:1"
        tech_cap = "1% – 3%（高企软著凑数硬封顶）"
        flags.append(f"COPYRIGHT_PADDING_BUBBLE: 软著:专利畸形比达 {ratio_str}，典型零实质审查软著堆砌套高企")
    elif patents <= 1:
        tech_cap = "0% – 2%（极低原创专利硬封顶）"
        flags.append(f"NEAR_ZERO_PATENTS: 专利仅 {patents} 项，无底层技术壁垒")

    inflation_pct = None
    if claimed_total is not None and claimed_total > actual_total:
        inflation_pct = round((claimed_total - actual_total) / claimed_total * 100, 1)
        flags.append(
            f"WEBSITE_IP_INFLATION: 官网宣称 {claimed_total}+ 项 vs 官方底库实核 {actual_total} 项（注水率 {inflation_pct}%）——触发虚假宣传一票否决红线！"
        )

    return {
        "patents": patents,
        "copyrights": copyrights,
        "actual_total": actual_total,
        "claimed_total": claimed_total,
        "copyright_to_patent_ratio": ratio,
        "website_inflation_pct": inflation_pct,
        "recommended_tech_hard_cap": tech_cap,
        "flags": flags,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Forensic DD Identifier & IP Bubble Verifier")
    parser.add_argument("--uscc", help="18-character Unified Social Credit Code (统一社会信用代码)")
    parser.add_argument("--icp", help="MIIT ICP filing string (e.g., 沪ICP备158468572号)")
    parser.add_argument("--est-year", type=int, help="Company establishment year (e.g., 2020)")
    parser.add_argument("--patents", type=int, help="Verified patent count from official registry")
    parser.add_argument("--copyrights", type=int, help="Verified software copyright count")
    parser.add_argument("--claimed-total", type=int, help="Total patents+copyrights claimed on company website")
    args = parser.parse_args()

    output = {}
    exit_code = 0

    if args.uscc:
        res = verify_uscc(args.uscc)
        output["uscc_check"] = res
        if not res["valid_checksum"]:
            exit_code = 1

    if args.icp:
        res = verify_icp(args.icp, args.est_year)
        output["icp_check"] = res

    if args.patents is not None and args.copyrights is not None:
        output["ip_bubble_check"] = analyze_ip_bubble(args.patents, args.copyrights, args.claimed_total)

    if not output:
        parser.print_help()
        return 2

    print(json.dumps(output, ensure_ascii=False, indent=2))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
