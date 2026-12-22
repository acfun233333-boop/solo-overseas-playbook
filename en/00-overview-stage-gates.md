# Solo AI Overseas Playbook (00): Overview — Stage Gates, WIP Cap & 10 Fatal Pitfalls

> **Scope**: Master execution blueprint for solo founders building global tool sites and lightweight B2B SaaS. No macro essays—only **how to prevent AI false progress, what evidence unlocks each gate, and when to slam the brakes**.

---

## 0. Two Core Concepts: Framework Playbook & WIP Cap

- **Framework Playbook**: A construction blueprint rather than an opinion blog. Every unit specifies exact **Inputs, Actions, Outputs, Verification Evidence, and Fallback Rules**.
- **WIP Cap (Work-In-Progress Telemetry Gate)**: In the AI coding era, the deadliest risk for a one-person company is **overproduction creating the illusion of progress**—shipping three static sites, ten blog posts, and twenty shorts in a week without a single real market feedback loop.
  - **Hard Rule**: Never start Batch N+1 (a new site, new page cluster, or new content batch) until Batch N returns **real external telemetry** (organic impressions, verified high-intent replies, funnel completions, or settled payments).

---

## 1. Five-Stage Roadmap & Stage Gates

**Table 0-1 — Five-Stage Gate Matrix**

| Stage | Entry Condition | Core Execution | Revenue Shape | Primary Risk | Mandatory Exit Evidence |
|---|---|---|---|---|---|
| **1. 4-Entry Discovery**<br/>(Day 1–3) | Target high-ARPU market chosen (e.g., US / JP) | Keyword, Site, Event, Money 4-entry scan + 6D cross-check | None yet | Chasing low-KD vanity terms with zero willingness to pay | 1 completed 6D sheet + ≥3 paid competitor proofs |
| **2. Single-Entity Launch**<br/>(Day 4–7) | Niche passed manual SERP review | Custom domain + SSG/SSR site + 6-type star skeleton + security baseline | None yet | Free subdomain sprawl or empty client-side SPA shell | Raw HTML exposes real `<h1>` & tables; GSC + Bing wired |
| **3. SEO × GEO & Cold Start**<br/>(Day 8–45) | Site crawlable and telemetry active | Allow AI crawlers + intent clusters + 18h matched cold-start test + pSEO social | Early validation leads | Zero-follower posting dead ends or scaled spam penalty | Real long-tail impressions or strong 18h high-intent signal |
| **4. Free Tool + Paywall**<br/>(Day 46–60) | Real users complete the free core task | 99% login-free utility for authority + in-place AHA paywall + transparent pricing | $20+ one-time or high-anchor annual | Penny-RPM ad trap or full-page checkout drop-off | Server-verified checkout unlock + security headers passed |
| **5. Process Funnel Compounding**<br/>(Day 61–90) | First real payments or high-intent conversions | Step-level funnel + country × device matrix + `client_error` logging + `?via=` tracking | Compounding SaaS / B2B | Staring at total PV while conversion leaks go unseen | Top-2 funnel bottlenecks fixed + Day-90 scale/archive memo |

**Figure 0-1 — Stage-Gate Flow With WIP Cap Circuit Breaker**

```mermaid
flowchart LR
    A["1. 4-Entry Discovery<br/>Day 1–3"] -->|"Paid proof verified"| B["2. Single-Entity Launch<br/>Day 4–7"]
    B -->|"Raw HTML + GSC/Bing"| C["3. SEO x GEO Cold Start<br/>Day 8–45"]
    C -->|"Impressions / 18h proof"| D["4. AHA Paywall Loop<br/>Day 46–60"]
    D -->|"Verified payout + security"| E["5. Funnel Compounding<br/>Day 61–90"]
    C -.->|"No real telemetry: WIP Cap"| F["HALT New Production<br/>Fix Upstream Bottleneck Only"]
    F -.-> C
```

---

## 2. Asset Compounding Hierarchy: Why Skip Cheap Site Farms

**Figure 0-2 — Single-Entity Asset Pyramid**

```mermaid
flowchart TB
    L1["Foundation: Custom Domain Entity + Pre-Rendered SSG/SSR Base"] --> L2["Traffic Layer: 6 Star Page Types (Core / Related / Scenario / Compare / Tool / Long-Tail)"]
    L2 --> L3["Citation Layer: Google + Bing Dual Indexing + GEO Answer Blocks + pSEO Social"]
    L3 --> L4["Monetization Layer: 99% Free Utility + $20+ Self-Serve Paywall + Affiliate Tracking"]
    L4 --> L5["Moat: Process Funnel Data + Buyer Trust + Exit-Ready Cash-Flow Asset"]
```

---

## 3. 90-Day Master Execution Schedule

**Table 0-2 — 90-Day Construction & Acceptance Table**

| Window | Core Tasks | Deliverables | Acceptance Gate (Illustrative) | Fallback If Unmet |
|---|---|---|---|---|
| **Day 1–3** | 4-entry scan + 6D check + manual SERP inspection | Completed 6D niche sheet | 1 high-ARPU US/JP pain point locked | Rescreen immediately; cap at 3 days |
| **Day 4–7** | Custom domain + SSG/SSR deploy + `_headers` + GSC/Bing | Live custom-domain MVP | `curl` shows real H1 & tables; dual sitemaps live | Fix rendering & crawlability; zero new pages |
| **Day 8–21** | Ship 10–20 core star pages + 18h matched outreach test | Star page batch + 18h log | Positive reply/like signal or initial indexing | Trigger WIP Cap; refine hook or stop |
| **Day 22–45** | Social pSEO carousels/demos + GEO answer blocks + links | pSEO media pack + GEO pages | Real GSC impressions; Bing indexing/citations | Diagnose strictly upstream-to-downstream |
| **Day 46–60** | In-place AHA paywall + transparent pricing + signed webhook | Verified checkout + cancel flow | End-to-end live test checkout unlocks cleanly | Fix billing & UX before driving traffic |
| **Day 61–90** | Funnel telemetry + country × device audit + `client_error` | Funnel report + Day-90 memo | Top leak fixed with measured before/after delta | Scale winners; archive non-payers cleanly |

---

## 4. Ten Fatal Solo Overseas Pitfalls (Field-Tested Summary)

**Table 0-3 — Pitfalls, Symptoms, and Hard Fixes**

| # | Pitfall | Symptom | Consequence | Hard Fix |
|---|---|---|---|---|
| 1 | **AI False-Progress Illusion** | Building 5 sites and dozens of videos in a week with zero clicks | Dilutes scarce human distribution & account safety budget | Enforce **WIP Cap**: no new batch until external telemetry returns |
| 2 | **Free Subdomain Penny-RPM Ads** | Hosting teen/casual tools on free subpaths with popup ads | Sub-cent RPM; unscalable cash flow and zero exit value | Target US/JP high-ARPU pain with custom domain + $20+ paywall |
| 3 | **One-Keyword-One-Domain Sprawl** | Buying a new domain or repo for every minor calculator | Fragments authority, bloats Cloudflare/Stripe/GSC risk | Consolidate one niche into **1 Entity with 6 star page types** |
| 4 | **Volume/KD-Only Selection** | Chasing high search volume & low KD blindly | Collides with dozens of identical AI clones nobody pays for | Use 4-Entry discovery + 6D cross-check requiring payment proof |
| 5 | **Empty SPA Shell Killing GEO** | Raw HTML `<h1>` says `Loading...`; tables need JS to render | Most AI crawlers skip JS and see an empty page | Pre-render core text, FAQs, and parameter tables in raw HTML |
| 6 | **Google-Only Indexing Blindspot** | Wiring GSC only while ignoring Bing Webmaster & `robots.txt` | Misses Bing index feeding ChatGPT Search & Copilot | Explicitly allow AI bots + import GSC to Bing + enable IndexNow |
| 7 | **Zero-Follower Void Posting** | Posting product promos on fresh X/Reddit/DEV.to accounts | 0–34 views or silent Reddit removal; false market rejection | Use custom-domain long-tail SEO + 1v1 pain replies + 18h tests |
| 8 | **Fake Freshness & Content Flooding** | Bumping `lastmod` daily without edits or dumping 200 AI pages overnight | Erodes domain trust and risks scaled content spam penalties | Follow traffic-light rules: batch yellow changes and wait 2–4 weeks |
| 9 | **Aggregate-PV Blindness** | Watching only daily PV and total orders when nobody buys | Endless blind UI tweaks without knowing where users drop | Track step funnel, country × device splits, and `client_error` logs |
| 10 | **Leaking Private Strategy Publicly** | Listing unregistered domains or exit ledgers in public repos/hubs | Competitors squat domains and map your private portfolio | Run automated desensitization checks before every public push |

---

## 5. Quick Glossary

| Term | Plain-English Definition |
|---|---|
| **Entity** | A cohesive brand domain recognized by search engines and LLMs via unified pages, tools, and consistent facts |
| **GEO** | Generative Engine Optimization—structuring pages to be cited by ChatGPT Search, Google AI Overviews, Copilot, and Perplexity |
| **WIP Cap** | Hard cap blocking the next production batch until the current batch logs real external feedback |
| **AHA Moment** | The instant a user experiences real value (e.g., finishing a calculation or generating a preview) before seeing an upgrade prompt |
| **要問い合わせ (Contact for Price)** | Opaque Japanese B2B sales friction ("inquire for quote") signaling an opening for transparent self-serve tools |
| **pSEO Social** | Treating every 5-slide carousel or 60s demo as a dedicated long-tail SEO page answering exactly one query |

---

**Next**: [01 — Stage 1: 4-Entry Niche Discovery & Single-Entity Star Site](01-stage1-niche-and-entity-site.md)
