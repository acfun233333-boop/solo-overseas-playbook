---
name: indie-launch-gate
description: Use before launching or scaling an overseas indie tool site or lightweight B2B SaaS; runs an evidence-based SEO, GEO, security, and monetization readiness gate with a PASS / FIX / BLOCK verdict and concrete per-finding proof, never a synthetic 0-100 score. 出海独立站上线前 SEO/GEO/安全与商业门禁审计。
---

# Indie Launch Gate（出海站点上线前门禁审计）

Run an evidence-backed pre-launch and pre-scaling readiness audit for a solo/indie overseas tool site or lightweight B2B SaaS.

## The Iron Law

**No evidence, no verdict; no synthetic scores.**

- Never emit a made-up score like `84/100`. Report domain-level states (`PASS`, `PARTLY`, `FAIL`, `N/A`, `NOT ASSESSED`) plus one overall gate verdict: **PASS / FIX / BLOCK**.
- Every `FAIL` or `PARTLY` finding must cite concrete evidence (command output, raw HTML snippet, response header, file path, or dashboard observation).
- If an item cannot be verified locally (e.g., live GSC/Bing dashboard), mark it `NOT ASSESSED` and specify the exact check for the operator.
- Never extrapolate revenue, search volume, or conversion lift.

## Audit Scope (6 Mandatory Gates)

### Gate 1 — Raw HTML & GEO Crawlability (Veto Gate)
1. **No empty shell / `Loading...` H1**: Inspect raw HTML without executing JS (`curl` or built `dist/*.html`). First `<h1>` must contain real semantic text, not a loading placeholder.
2. **Core value pre-rendered**: Key explanation copy, comparison/parameter tables, and FAQs exist in raw HTML so non-JS AI crawlers can read them.
3. **AI crawlers allowed**: `robots.txt` does not accidentally block `Googlebot`, `Bingbot`, `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, or `PerplexityBot` on public pages.
4. **Canonical & Sitemap hygiene**: `sitemap.xml` and `<link rel="canonical">` contain only production custom domain URLs (no `localhost`, staging links, or renamed dead paths).

### Gate 2 — Entity & Architecture Hygiene
1. **Single-Entity Star Structure**: Core, related, use-case, comparison, template, and troubleshooting pages live under one cohesive domain with bidirectional internal links (within 3 clicks from Home).
2. **Search-intent isolation**: One primary intent maps to one canonical URL (no keyword cannibalization across near-duplicate pages).
3. **Multilingual alignment** (if enabled): Language switcher works on header/footer and `hreflang` pairs match valid URLs.

### Gate 3 — B2B Security & Resilience Baseline (Veto Gate for Paid / B2B Sites)
1. **Security headers present**: Deployment config (`_headers` / edge rules) sets `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, and `Referrer-Policy`.
2. **Formula-injection defense** (if exporting CSV/Excel): Cells starting with `=`, `+`, `-`, `@` are escaped before export.
3. **Server-verified payment unlock**: Paid features verify checkout session signature server-side; never trust client query strings or raw `localStorage`.
4. **Numeric boundary safety**: Calculators guard against `NaN`, `Infinity`, empty input, and division-by-zero via `Number.isFinite()`.

### Gate 4 — Monetization & AHA Funnel
1. **Low-friction AHA path**: Visitor can complete one real core task without forced upfront login.
2. **Transparent pricing & in-place upgrade**: Pricing clearly displays currency/terms (no hidden "contact sales" wall for self-serve tiers) and upgrade modal triggers right at the AHA moment.
3. **Attribution ready**: Referral parameter (e.g., `?via=`) persists through checkout metadata.

### Gate 5 — Process Telemetry & Dual Indexing
1. **Dual indexing wired**: Both Google Search Console and Bing Webmaster Tools (plus IndexNow where applicable) are verified or queued with owner action.
2. **Process funnel events**: Key steps (landing → core start → core complete/AHA → paywall open → checkout start) and frontend `client_error` logging are instrumented, not just aggregate pageviews.

### Gate 6 — Public Repo & Showcase Desensitization (Veto Gate for Open-Source / Public Pages)
1. **Zero secret leakage**: No API keys, service-account JSONs, private webhook secrets, or local profile paths.
2. **Zero strategic asset exposure**: No unregistered target domain wishlists, private exit ledgers, or internal admin endpoints in public files.

## Decision Logic

```mermaid
flowchart TD
    V1{"Any Veto Gate FAIL?<br/>(Empty H1 / Unverified Pay Unlock /<br/>Missing Security Headers on B2B /<br/>Secret or Asset Leakage)"}
    V1 -->|"Yes"| BLK["BLOCK: Fix veto findings before launch or publish"]
    V1 -->|"No"| V2{"Any non-veto FAIL or<br/>critical PARTLY gap?"}
    V2 -->|"Yes"| FIX["FIX: Apply prioritized fixes and re-run gate"]
    V2 -->|"No"| PASS["PASS: Cleared for launch and 18h/GSC observation"]
```

## Required Output Format

```markdown
# Indie Launch Gate Report: <site-or-repo>

## Verdict: PASS | FIX | BLOCK
Reason (2-3 factual sentences tied directly to findings):

## Gate Summary
| Gate | Status | Key Observation |
|---|---|---|
| 1. Raw HTML & GEO Crawlability | PASS / PARTLY / FAIL / NOT ASSESSED | ... |
| 2. Entity & Architecture | ... | ... |
| 3. B2B Security & Resilience | ... | ... |
| 4. Monetization & AHA Funnel | ... | ... |
| 5. Process Telemetry & Indexing | ... | ... |
| 6. Public Desensitization | ... | ... |

## Prioritized Findings
| # | Severity | Gate | Finding | Concrete Evidence | Minimal Fix | How to Retest |
```

## Boundary

Passing this gate eliminates technical, GEO, security, and tracking self-sabotage. It does **not** guarantee rankings, AI citations, or revenue — market demand must still be validated via real search impressions, 18-hour high-intent outreach feedback, and actual paid checkouts.
