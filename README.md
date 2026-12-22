<div align="center">

# 一人公司 AI 出海实战手册 · Solo AI Overseas Playbook

**从工具站到海外付费闭环 · 90 天框架型行动 Playbook**

[简体中文文档](zh/README.md) · [English Documentation](en/README.md)

「词·站·事件·钱」四入口选品 → 单主站星型 SEO × GEO → 零粉 18h 冷启动证真 → 透明定价 AHA 付费墙 → 过程漏斗复利

![Bilingual](https://img.shields.io/badge/Docs-中文%20%7C%20English-2ea44f)&nbsp;
![Diagrams](https://img.shields.io/badge/Mermaid%20流程图-22%20张-8250df)&nbsp;
![Templates](https://img.shields.io/badge/开箱即用模板-4%20份-0ea5e9)&nbsp;
![Prompts](https://img.shields.io/badge/可复制提示词-10%20条-f59e0b)&nbsp;
![Skill](https://img.shields.io/badge/Agent%20Skill-上线前门禁审计-0969da)

</div>

---

## 🌐 选择语言 / Choose Your Language

| 语言 / Language | 入口 / Entry | 包含内容 / Contents |
|---|---|---|
| **简体中文** | [zh/README.md](zh/README.md) | 总纲 00 + 三阶段实操 01–03 + 收款税务合规 04（WIP Cap、日本空白选品、SEO×GEO、0 粉冷启动与 MoR 避坑） |
| **English** | [en/README.md](en/README.md) | Full English mirror (`00`–`04`): 4-Entry Discovery, Single-Entity SEO×GEO, 18h Cold Start, AHA Paywall & MoR Compliance |

**路线图 / Roadmap**：[中文详版](zh/ROADMAP.md) · [English Edition](en/ROADMAP.md) · **快捷入口**：[10 条提示词总册](PROMPTS.md) · [4 份实操模板](templates/README.md) · [上线门禁 Skill](skills/indie-launch-gate/SKILL.md)

---

## 🗺️ 五阶段行动路线（按证据晋级，不按日历晋级）

```mermaid
flowchart LR
    S1["① 四入口选品<br/>Day 1–3"] -->|"六维验证+竞品收费证据"| S2["② 单主站星型上线<br/>Day 4–7"]
    S2 -->|"原始HTML可抓+GSC/Bing"| S3["③ SEO×GEO+0粉冷启动<br/>Day 8–45"]
    S3 -->|"18h证真或首批展现"| S4["④ 免费工具+AHA付费墙<br/>Day 46–60"]
    S4 -->|"安全头+服务端验单"| S5["⑤ 过程漏斗复利<br/>Day 61–90"]
```

> **核心底线**：AI 产能 ≠ 业务进度；搜索量 ≠ 真实生意；0 粉空发 ≠ 市场证伪；汇总 PV ≠ 排障依据。上一批产物拿到真实外部回执前，触发 **WIP Cap** 强制停产。

---

## 📊 真实数据与案例区 / Verified Dashboards (Replace Before Publishing)

> 公开前请将你的真实脱敏 GSC / Bing / Stripe 后台原图放入 `assets/` 并替换下表。**坚持只放可点开复现的原始截图，不写「暴涨 300%」式宣传语。**

| 维度 / Pillar | 推荐原图文件 / Asset Slot | 核验口径 / Policy |
|---|---|---|
| **SEO 搜索流量** | `assets/gsc-impressions.png` | 仅报原始曝光、点击、CTR、平均排名 |
| **GEO AI 引用** | `assets/bing-ai-citations.png` | 区分“引用数”与“访问量”，不做虚假换算 |
| **冷启动 18h 证真** | `assets/cold-start-18h.png` | 记录真实样本数、原作者回复/点赞率 |
| **海外付费闭环** | `assets/payment-proof.png` | 只认实际结算到账，不把工具估值当收入 |

---

## 🧰 开箱即用资产包 / Ready-to-Use Assets

| 资产 / Asset | 路径 / Path | 用途 / Purpose |
|---|---|---|
| **四入口 × 六维选品表** | [templates/niche-6d-scoring.csv](templates/niche-6d-scoring.csv) | 3 天内强制剔除伪需求与低壁垒撞词红海 |
| **单主站星型 URL 规划表** | [templates/star-entity-url-map.csv](templates/star-entity-url-map.csv) | 把 6 类词沉淀进 1 个主站 Entity，避免站群分散权重 |
| **18h 冷启动对照与 WIP Cap 表** | [templates/cold-start-18h-log.csv](templates/cold-start-18h-log.csv) | 记录高意图 1v1 通道与对照组，用硬数据止损或加码 |
| **周度过程漏斗复盘模板** | [templates/weekly-funnel-review.md](templates/weekly-funnel-review.md) | 追踪每步流失、国家×设备、前端 `client_error` 与红绿灯变更 |
| **10 条核心提示词总册** | [PROMPTS.md](PROMPTS.md) | 全套「输入 → 提示词 → 输出 → 红线」一键复制 |
| **上线前 6 门禁审计 Skill** | [skills/indie-launch-gate/SKILL.md](skills/indie-launch-gate/SKILL.md) | 给 Claude Code / Codex / Antigravity 直接执行的发布门禁 |
| **全仓质检脚本** | [scripts/validate_repo.py](scripts/validate_repo.py) | 自动检测死链、中英对称、Mermaid 平衡、徽章计数与敏感泄露 |

---

## 📁 仓库结构 / Repository Structure

```text
.
├── README.md                  # 双语总入口（本文件）
├── ROADMAP.md                 # 双语路线图入口
├── PROMPTS.md                 # 10 条结构化提示词总册
├── zh/                        # 简体中文完整手册（README + ROADMAP + 00–04）
├── en/                        # English full mirror (README + ROADMAP + 00–04)
├── templates/                 # 4 份开箱即用 CSV / Markdown 执行模板
├── skills/indie-launch-gate/  # AI 编码代理可直接调用的上线前门禁 Skill
└── scripts/validate_repo.py   # 仓库链接、对称性与脱敏合规校验脚本
```

---

## 💬 交流与反馈 / Contact

<div align="center">

<!-- 发布前可将脱敏二维码放至 assets/contact-qrcode.png 并取消注释 -->
<!-- <img src="assets/contact-qrcode.png" alt="Contact QR" width="220"/> -->

**欢迎通过 GitHub Issues 交流独立出海、SEO × GEO 改造与 0 粉冷启动实战。**

If this field-tested playbook helped you skip dead ends, **Star ⭐ / Fork / Open an Issue**.

</div>
