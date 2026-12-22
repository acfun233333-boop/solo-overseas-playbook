# Solo AI Overseas Playbook (02): Stage 2 — SEO × GEO Overhaul & Zero-Follower Cold Start (Day 8–45)

> **Position**: Day 8–45.
> - **Entry**: Custom-domain entity is live, raw HTML is readable, and GSC + Bing are verified.
> - **Exit Evidence**: First real long-tail impressions in GSC/Bing plus completed 18-hour matched-window cold-start proof.
> - **Out of Scope**: Posting promotional threads from 0-follower accounts to chase 4-hour bookmark rates, dumping hundreds of thin AI articles overnight, or faking `lastmod` dates.

---

## 1. Dual-Engine SEO × GEO: Make Both Humans and LLMs Understand Your Site

SEO earns rankings in traditional search; GEO earns citations inside ChatGPT Search, Google AI Overviews, Bing Copilot, and Perplexity.

### 1.1 Six Non-Negotiable Technical Checks

| # | Check | Why Failure Is Fatal | Standard Implementation |
|---|---|---|---|
| 1 | **Kill `Loading...` Raw H1** | Non-JS AI crawlers read raw HTML only | Pre-render semantic `<h1>` at build time (SSG/SSR) |
| 2 | **Pre-Render Core Tables & FAQs** | Client-only calculators/tables look empty to LLM fetchers | Emit reference tables, multipliers, and FAQs directly into HTML; layer JS on top |
| 3 | **Explicitly Allow AI Crawlers** | Accidental blocks remove you from AI answer pools | Allow `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, `CCBot` in `robots.txt` |
| 4 | **Sync GSC → Bing + IndexNow** | Bing's index feeds ChatGPT Search and DuckDuckGo | Import GSC into Bing Webmaster on Day 1 and ping IndexNow on deploy |
| 5 | **Front-Load Answer Blocks** | AI summaries extract crisp opening definitions & tables | Open every page with a 3-sentence direct answer (who, what, limits/pricing) + consistent entity facts |
| 6 | **Schema & Mobile Speed Floor** | Heavy upfront JS bundles (e.g., ~900KB spreadsheet parsers) wreck mobile LCP | Add accurate `SoftwareApplication`/`FAQPage`/`HowTo` schema; lazy-load heavy parsers on interaction |

**Figure 2-1 — Dual-Engine SEO × GEO Content Pipeline**

```mermaid
flowchart LR
    K["High-Intent Long-Tail Pool"] --> B["Page Brief<br/>Opening Answer Block + Table"]
    B --> H["SSG Pre-Rendered Page<br/>Real H1 + Schema"]
    H --> I["Dual Submission<br/>GSC Sitemap + Bing IndexNow"]
    I --> M["Weekly Telemetry Loop<br/>GSC Impressions/CTR + Bing AI Citations"]
    M -->|"Impressions but low CTR: tune Title"| H
    M -->|"Zero indexing: fix technical/quality gate"| K
```

---

## 2. Change Traffic Lights (Protect Domain Trust)

Treat major edits as staged rollouts, not overnight rewrites.

| Scope | 🟢 Green (Ship & Log) | 🟡 Yellow (Batch Rollout, Wait 2–4 Weeks) | 🔴 Red (Never Do All at Once) |
|---|---|---|---|
| **Body Copy** | Fix typos, dead links, outdated official specs/rules | Restructure core landing pages or shift target clusters | Bumping `lastmod` or publish dates daily without real content updates |
| **Title Tags** | Fix duplicate or off-topic default titles | Optimize CTR in small batches for high-impression/low-click URLs | Changing titles 3× a week to gamble on rankings or stuffing fake years |
| **Layout & URLs** | Speed fixes, mobile layout bugs, accessibility tags | Redesign internal link modules section by section | Overnight sitewide URL rewrites without 1-to-1 `301` redirects |
| **Adding Pages** | Ship 10–20 vetted core pages, then publish steadily | Roll out pSEO clusters in batches gated by indexation rate | Dumping hundreds of thin, template-spam AI pages onto a brand-new domain |

> **Manual Indexing Rate Limit**: Clicking "Request Indexing" repeatedly inside GSC triggers reCAPTCHA throttling quickly. Rely on clean `sitemap.xml`, internal links, and Bing IndexNow for bulk URLs; reserve manual GSC requests for your top 2–3 priority landing pages.

---

## 3. Zero-Follower Cold Start: 18-Hour Proof or Halt

Copying big-account playbooks ("post a launch thread and require ≥2% bookmark rate in 4 hours") produces false negatives when starting from zero followers.

### 3.1 Why Zero-Follower Void Posting Fails
- **Fresh X / DEV.to accounts**: Standalone promo posts regularly stall at **0–34 impressions**—statistically meaningless noise.
- **Low-Karma (≤1) Reddit accounts**: Posting links triggers silent AutoModerator removal (looks posted to you, invisible in incognito).
- **Off-Niche Legacy Video Channels**: Uploading a new vertical onto an old channel tagged for another niche (e.g., gaming) feeds the wrong audience and stalls at single-digit views.

### 3.2 Three Proven Zero-Follower Channels + 18h Matched Test

Use ready log: [`templates/cold-start-18h-log.csv`](../templates/cold-start-18h-log.csv).

**Figure 2-2 — 18-Hour Matched-Window Validation & Halt Flow**

```mermaid
flowchart TD
    S["Live MVP + Free Core Utility"] --> C1["Channel A: 1v1 High-Intent Replies<br/>Real-Time X Pain Threads / Compliant Forums"]
    S --> C2["Channel B: Technical Deep-Dive<br/>Zenn (JP) / Niche Engineering Posts"]
    S --> C3["Channel C: pSEO Social Assets<br/>1 Carousel or 60s Demo = 1 Query"]
    C1 --> E["18-Hour Matched-Window Review"]
    C2 --> E
    C3 --> E
    E -->|"High Author Like/Reply Rate or Organic Saves"| GO["VALIDATED: Double Down on Winning Hook"]
    E -->|"Zero Pull After Ruling Out Account Blocks"| STOP["WIP CAP HALT: Pivot Hook or Archive"]
```

**Table 2-1 — Cold-Start Channel Guardrails**

| Channel | What Works | What Kills Your Effort |
|---|---|---|
| **X (1v1 Pain Replies)** | Find real-time complaints, solve the concrete step first, then casually mention your login-free helper; inspect prior replies to avoid double-pinging | Broadcasting hard-sell main posts from a 0-follower account; scripted reply spam |
| **Zenn (Japan Tech)** | Keep Japanese titles under 70 characters; lead with a reproducible template + transparent tool; space posts ≥24–48h on new accounts | Burst-publishing 3+ articles within 48h on a brand-new handle; forgetting visibility toggles |
| **Reddit** | Read subreddit sidebar rules before commenting; deliver complete standalone help | Dropping naked links from Karma ≤1 accounts without checking incognito visibility |
| **YouTube AIO Demos** | Create focused 16:9 walkthroughs with exact `0:00` chapter timestamps computed from real audio durations (for Key Moments); link channel in GSC | Mixing unrelated verticals on one legacy channel; cluttered non-standard symbols in titles |
| **pSEO Social** | Every 5-slide carousel or 60s screen demo answers exactly one searchable long-tail query and feeds LLM corpora | Burning energy on generic "personal brand" commentary with zero search intent |

---

## 4. Copy-Paste Prompts (3 Units)

### Prompt 1 — GEO Answer-Block Rewrite
- **Input**: Existing page copy + exact natural-language user question.

```text
Act as an SEO x GEO content architect.
Target query: [Exact search query or AI prompt]
Current draft: [Paste copy]

Without inventing any data or claims, restructure this page for AI citation:
1. Opening Direct Answer Block (80–120 words): crisp verdict + who it fits + explicit limits.
2. Structured Comparison/Spec Table: one verifiable fact per row; remove marketing fluff.
3. 3–5 FAQ items phrased as real user questions with direct first-sentence answers.
4. List every sentence in the original draft that needs a dated source link or manual verification.
```
- **Output**: Drop-in GEO page skeleton.
- **Red Line**: Never allow AI to invent test results, testimonials, or unverified pricing.

### Prompt 2 — Non-Spammy 1v1 Pain Reply
- **Input**: Real user complaint post + exact step your login-free tool automates.

```text
Draft 2 concise, peer-to-peer replies (English or Japanese) to this real user question:
Original post: [Paste]
Step my login-free tool automates: [Describe]

Rules:
1. Give a genuinely useful manual workaround or edge-case tip in the first 2 sentences.
2. Mention in one understated closing line that you built a small login-free web helper for that step—no hype, no exclamation marks.
3. Under 60 English words (or 150 Japanese characters).
```
- **Output**: High-signal human reply drafts.
- **Red Line**: Manually review context and community rules before posting; never auto-blast.

### Prompt 3 — 5-Slide pSEO Carousel Script
- **Input**: 1 specific long-tail query + corresponding utility workflow.

```text
Create a 5-slide carousel script (1080x1350) answering one exact long-tail query: "[Insert query]"
- Slide 1 (Hook): Restate the search pain + 1 counter-intuitive takeaway (≤15 words).
- Slide 2 (Common Mistake): Why the default manual approach breaks.
- Slide 3 (3-Step Method): Minimal step-by-step fix.
- Slide 4 (Output Sample): What the clean deliverable/result looks like.
- Slide 5 (CTA): How to try it login-free + why to bookmark.
Keep every slide scannable in 3 seconds on mobile. Zero AI clichés.
```
- **Output**: Ready copy for visual carousel templates.
- **Red Line**: Never display fabricated metrics on slides.

---

## 5. Stage 2 Exit Gate (Day 45)

- [ ] `robots.txt` allows AI bots; GSC and Bing Webmaster are both active;
- [ ] At least one 18h matched cold-start round is logged with objective reply/save counts;
- [ ] Real long-tail impressions appear in GSC, with upstream fixes logged before downstream tweaks;
- [ ] Zero WIP Cap violations (no second site spawned without real feedback from site #1).

All checked → proceed to [03 — Stage 3: AHA Paywalls, B2B Security Baseline & Process Funnel](03-stage3-monetization-and-funnel.md).
