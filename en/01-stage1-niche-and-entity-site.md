# Solo AI Overseas Playbook (01): Stage 1 — 4-Entry Niche Discovery & Single-Entity Star Site (Day 1–7)

> **Position**: Day 1–7.
> - **Entry**: Commitment to high-ARPU markets (US / JP / developed English markets) instead of low-RPM casual ad farms.
> - **Exit Evidence**: 1 verified 6D niche sheet + 1 live custom-domain single-entity MVP (raw HTML readable + GSC & Bing wired).
> - **Out of Scope**: 30-day business plans, buying 5 domains at once, or building a heavy auth backend before validation.

---

## 1. Niche Discovery (Day 1–3): Why Volume & KD Alone Fail

Relying purely on keyword tools creates two classic traps: high-volume terms backed by zero buying intent, and crowded "AI tool" terms already flooded by dozens of clones.

### 1.1 Four Discovery Entries (Keyword · Site · Event · Money)

| Entry | Where to Look | Signal You Want |
|---|---|---|
| **Keyword (Task Intent)** | Queries about saving hours, avoiding compliance fines, generating deliverables, or fixing specific errors | User arrives with an urgent job to finish, not idle curiosity |
| **Site (Proven Benchmarks)** | Indie tool sites or micro-SaaS already charging visibly—inspect their free entry pages and paywalls | Proven "free utility traffic → paid deliverable" bridge |
| **Event (Rule / Version Shifts)** | New tax/security mandates, platform fee changes, or version updates | Legacy sites become outdated; first-hand verified data ranks fast |
| **Money (Active Spend Friction)** | Competitor complaints on Reddit/X, G2 reviews, and opaque enterprise directories | Buyers already pay—they just hate the legacy friction |

### 1.2 Six-Dimension Cross-Validation Matrix

Use ready template: [`templates/niche-6d-scoring.csv`](../templates/niche-6d-scoring.csv).

**Table 1-1 — Mandatory 6D Validation**

| Dimension | How to Verify | Pass Threshold (Illustrative) | Action If Failed |
|---|---|---|---|
| **1. Traffic Mix** | Check whether top 5 sites rely on organic search, social, or direct | Clear repeatable organic search or niche community channel | Skip niches dependent purely on big influencer personal brands |
| **2. 5-Year Trend** | Pull 5-year Google Trends | Evergreen or steadily rising; **kill seasonal spikes < 7 days away** | Avoid short-lived holiday/fad traps |
| **3. Backlink Reality** | Manually inspect top 10 SERP domains | Indie sites, inner tool pages, or forum threads appear in top 10 | Narrow to a sharper long-tail job if all 10 are giants/gov |
| **4. Homepage vs. Inner Page** | Check if SERP winners are brand homepages or inner pages | Inner utility/guide pages rank cleanly | Decides whether to build a standalone entity or an inner page |
| **5. Paid Ads & Checkout Proof** | Look for Google Ads and public Pricing pages | At least 3 competitors visibly charge or buy search ads | **Downgrade any niche lacking commercial proof** |
| **6. Task Depth & Dwell** | Walk through a competitor workflow yourself | User must compute, verify, compare, or export a real artifact | Skip trivia queries fully answered by a 2-sentence AI Overview |

### 1.3 Japan B2B Wedge: Scanning for 「要問い合わせ」 Friction

When screening Japanese B2B or workflow tools, run a 5-minute manual Google Japan check:
1. Search the core Japanese business query on Google Japan.
2. Check if Page 1 is dominated by **traditional vendor sites hiding pricing behind "要問い合わせ (Contact Sales)"** alongside scattered **note / Qiita text articles**.
3. When that gap appears, shipping a **transparent self-serve tier ($29–$49 one-time or clear annual) + login-free in-browser trial + clean JP/EN UX** cuts straight through SMB procurement friction and earns far higher organic bookmarks on Zenn and X than saturated English SERPs.

**Figure 1-1 — Four-Entry to Single-Niche Funnel**

```mermaid
flowchart TB
    A["4-Entry Screening<br/>Keyword / Site / Event / Money"] --> B["6D Cross-Validation<br/>Trends · SERP · Paid Proof"]
    B --> C{"Proven Willingness to Pay<br/>+ Clear UX/Pricing Friction?"}
    C -->|"No"| D["Reject Early<br/>Do Not Build"]
    C -->|"Yes"| E["Lock 1 Niche Entity<br/>Map 6 Star Page Types"]
```

---

## 2. Architecture (Day 4–7): Build 1 Star Entity, Not 10 Orphan Sites

### 2.1 Why Avoid One-Keyword-One-Domain Sprawl

Spinning up a fresh domain or subdomain for every single calculator fragments backlinks, multiplies Cloudflare/Stripe/GSC compliance surfaces, and strands your work when one keyword cools off.

**Better architecture: Single-Entity Star Structure**—consolidate all six search-intent clusters inside **one cohesive custom-domain Entity** connected by bidirectional internal links. Template: [`templates/star-entity-url-map.csv`](../templates/star-entity-url-map.csv).

**Figure 1-2 — Single-Entity 6-Type Star Architecture**

```mermaid
flowchart TB
    HUB["Entity Homepage<br/>One-Sentence Positioning & Value"]
    HUB --> P1["Core Utility<br/>Primary Login-Free Tool"]
    HUB --> P2["Related Utilities<br/>Adjacent Workflows"]
    HUB --> P3["Scenario Pages<br/>By Role / Industry / Compliance"]
    HUB --> P4["Comparisons & FAQs<br/>A vs B / Alternatives"]
    HUB --> P5["Templates & Checklists<br/>Ready-to-Use Deliverables"]
    HUB --> P6["Troubleshooting Guides<br/>Specific Errors & Edge Cases"]
    P1 <--> P3
    P2 <--> P4
    P5 <--> P6
```

### 2.2 Lean Production Stack & Day-7 Hard Floor

| Layer | Recommended Choice | Why It Fits Solo Founders | Hard Launch Floor |
|---|---|---|---|
| **Frontend** | Astro / Next.js (SSG/SSR) | Emits complete raw HTML immediately for Google and AI bots | **Zero client-only `Loading...` H1 or empty SPA shells** |
| **Hosting** | Cloudflare Pages / Vercel | Global edge caching, HTTPS, `_headers` security support | Launch on a **custom domain** from Day 1 for serious commercial tools |
| **Multilingual** | Subpaths `/en/`, `/ja/`, `/zh/` | Concentrates authority on one domain | Visible top/footer switcher + valid `hreflang` |
| **Dual Indexing** | GSC + Bing Webmaster | Google covers classic search; Bing feeds ChatGPT Search & Copilot | Submit both sitemaps on Day 1 + wire IndexNow |
| **Analytics & Billing** | GA4/Plausible + Stripe/Creem/Paddle | Defer heavy account databases; let users experience value first | Always verify payment unlock server-side via signed session lookup |

---

## 3. Copy-Paste Prompts (3 Units)

All prompts are also consolidated in [`PROMPTS.md`](../PROMPTS.md).

### Prompt 1 — 4-Entry × 6D Niche Screening
- **Input**: Target market (US / JP) + observed industry workflow friction.

```text
Act as an indie overseas SaaS & SEO product analyst.
Target market: [US or JP]
Workflow clue: [Describe the painful manual task or industry niche]

Generate 10 narrow wedges using the 4-entry method (Keyword, Site, Event, Money). For each wedge output:
1. Concrete job-to-be-done (not a vague category)
2. How existing competitors charge (mark "Verify manually" if unsure; never invent pricing)
3. Biggest legacy friction (e.g., hidden "contact sales" pricing, forced signup, desktop-only, outdated rules)
4. Ideal 99% login-free browser utility page to capture search authority
5. Six star page directions (Core / Related / Scenario / Comparison / Template / Troubleshooting)

Red line: Never fabricate search volume, conversion rates, or revenue figures. Mark missing data as "To Verify".
```
- **Output**: 10 candidate wedges with payment and friction hypotheses.
- **Red Line**: Manually open Page 1 of Google / Google Japan before spending a single dollar on a domain.

### Prompt 2 — Single-Entity Star URL & Internal Link Map
- **Input**: 1 validated niche + 20–50 real search queries.

```text
Map the following search queries into a single-domain Entity using 6 star page categories:
- /tools/... (Core & related utilities)
- /use-cases/... (Role/industry scenarios)
- /compare/... (Comparisons & alternatives)
- /templates/... (Downloadable checklists/templates)
- /guides/... (Troubleshooting & long-tail how-tos)
- /pricing, /security, /about (Commercial & trust base)

Rules:
1. One primary search intent = one canonical URL (zero cannibalization).
2. For each row specify: Target URL, direct-answer H1, pre-rendered raw HTML data block, and ≥2 bidirectional internal links.
3. Keep every page within 3 clicks of Home. Output a Markdown table.
```
- **Output**: Execution-ready URL & internal-link blueprint.
- **Red Line**: Never pad page counts with synonym URLs.

### Prompt 3 — Post-Build Raw HTML & GEO Pre-Check Script
- **Input**: Static output folder (e.g., `dist/`).

```text
Write a lightweight post-build check script for my dist/ output that fails with a non-zero exit code if:
1. Any HTML file lacks a unique <title>, <meta description>, or semantic <h1>, or contains placeholders like "Loading..." or "Untitled".
2. Core tool or comparison pages omit pre-rendered explanatory text and parameter/FAQ tables in raw HTML (without executing JS).
3. robots.txt blocks Googlebot, Bingbot, GPTBot, OAI-SearchBot, ClaudeBot, or PerplexityBot on public routes.
4. sitemap.xml contains localhost, staging URLs, or paths missing from dist/.
```
- **Output**: Automated CI/build gate script.
- **Red Line**: Always inspect **raw pre-JS HTML**, never rely solely on browser DevTools after JS hydration.

---

## 4. Stage 1 Exit Gate (Day 7)

- [ ] `curl -s <production-url>` shows real semantic `<h1>`, summary copy, and data/FAQ tables in raw HTML;
- [ ] Custom domain is live over HTTPS and usable on mobile viewports;
- [ ] `robots.txt`, `sitemap.xml`, Privacy, Terms, and Contact routes return `200 OK`;
- [ ] Both Google Search Console and Bing Webmaster Tools are verified with sitemaps submitted.

All checked → proceed to [02 — Stage 2: SEO × GEO Overhaul & Zero-Follower Cold Start](02-stage2-seo-geo-and-cold-start.md).
