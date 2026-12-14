# 6-Round Chain-of-Investigation Search Playbooks

Hard Rule: Execute **4–6 parallel `search_web` calls per round** across **6 rounds (minimum `≥24` total calls)**. Never stop after Round 1, and never repeat generic target-name queries in Rounds 2–6 — always inject the concrete entities (`SEED_1` through `SEED_5`) discovered in Round 1.

## Round 1: Registry Baseline & 5 Real Seed Extraction (5 parallel calls)
1. `"<全称>" 统一社会信用代码 OR 曾用名 OR 实缴 OR 参保人数`
2. `"<全称>" 股东 OR 法定代表人 OR 注册地址 OR 变更`
3. `"<全称>" 对外投资 OR 子公司 OR 分公司 参保人数`
4. `"<全称>" 官网 OR ICP备 OR 招聘 OR 外包 OR 驻场`
5. `"<全称>"` (check near-name famous entities for mandatory disambiguation)

**Extract 5 concrete real seeds before Round 2** (never copy placeholder labels):
- `SEED_1`: Former name / historical parent company
- `SEED_2`: Controlling shareholder / actual controller name
- `SEED_3`: 1–2 specific subsidiary or branch full names
- `SEED_4`: Registered/self-built building, industrial park, or land parcel name
- `SEED_5`: Core client giant / main business keyword

## Round 2: Capital Black History, Delistings & Equity Shell Tricks (5 parallel calls)
6. `"<SEED_1 or SEED_2>" 上市 OR 退市 OR 除牌 OR 港股 OR 谜网 OR 商誉减值 OR 暴雷`
7. `"<SEED_2>" 控股 OR 股权穿透 OR 合伙企业 变更 OR 退出 OR 关联企业`
8. `"<SEED_1 or 全称>" 剥离 OR 出售 OR 私有化 OR 业绩承诺 OR 关联交易`
9. `"<二股东或关联合伙企业全称>" 法定代表人 OR 股东 OR 参保人数`
10. `"<SEED_2实控人>" 诉讼 OR 处罚 OR 证监会 OR P2P OR 注销`

## Round 3: Industrial Land Grabs, Subsidies & Virtual Addresses (4 parallel calls)
11. `"<全称 or SEED_4>" 拿地 OR 产业用地 OR 宗地 OR 楼面价 OR 封顶`
12. `"<全称>" CMMI OR 高新技术企业 OR 科技型中小企业 OR 专精特新 OR 双软`
13. `"<全称 or SEED_3>" 研发财政奖补 OR 补贴 OR 资助 OR 购房补贴 site:gov.cn`
14. `"<注册门牌室号>" 集中登记 OR 虚拟地址 OR 孵化器`

## Round 4: Tech Reality, ICP Verification, Exact Bid Prices & Failed Bids (5 parallel calls)
15. `"<全称>" 专利 数量 OR 发明专利 OR 软著 OR 软件著作权 天眼查 OR 企查查`
16. `"<官网域名或ICP号>" 备案 OR 主办单位 OR 官网`
17. `"<全称>" 中标 "万元" OR "元/" OR "折扣率" OR "人/月" OR "候选人"`
18. `"<全称>" "初审" OR "废标" OR "未通过" OR "流标" OR "资格审查"`
19. `"<全称>" 招聘 薪资 "K" OR "13薪" OR 岗位职责`

## Round 5: Regulatory Fines, Subsidiary Executions & Labor Dark Side (5 parallel calls)
20. `"<全称>" 行政处罚 OR 罚款 OR 环保 OR 税务 OR 银保监 OR 住建 site:gov.cn`
21. `"<全称>" 劳人仲 OR 民初 OR 裁判文书 OR 劳动争议 OR 案号 site:gov.cn`
22. `"<SEED_3子公司全称>" 被执行人 OR 限高 OR 参保人数 OR 注销 OR 诉讼`
23. `"<全称 or 简称>" 待岗 OR 最低工资 OR 避雷 OR 加班 OR 大夜班 OR 单休 OR 裁员`
24. `"<全称>" 召回 OR 投诉 OR 黑猫投诉 OR 拖欠 OR 违约`

## Round 6: Targeted Kill-Shots & Counter-Evidence Stress Test (2–6 parallel calls)
Drill down on every anomaly surfaced in Rounds 1–5 (specific case numbers, exact disqualification reasons, 0-insured counterparties, land parcel specs, delisted stock announcements, or historical executive blowups) until every claim has verifiable primary-source evidence.
