# Solo AI Overseas Playbook (03): Stage 3 — AHA Paywalls, B2B Security Baseline & Process Funnel (Day 46–90)

> **Position**: Day 46–90.
> - **Entry**: Real organic impressions or high-intent cold-start pull verified; users complete the free core workflow.
> - **Exit Evidence**: Transparent self-serve paywall + B2B security baseline live; step-level funnel identifies top drop-off; Day-90 scale/archive memo complete.
> - **Out of Scope**: Betting monetization on penny-RPM popup ad networks, forcing upfront login walls before value, or guessing UX fixes from total PV alone.

---

## 1. Why Skip Penny-RPM Ad Farms on Free Subpaths

Casual entertainment tools on free subdomains often earn fractions of a cent per thousand impressions (sub-cent to low-dollar RPM), making meaningful cash flow or an exit nearly impossible for a solo operator.

**Higher-leverage solo monetization model**:
> **99% login-free utility pages to compound SEO/GEO authority + a transparent $20+ self-serve paywall (one-time pack or high-anchor annual subscription) triggered on high-value deliverables, big cost savings, or B2B peace of mind.**

---

## 2. Pricing Architecture & In-Place AHA Paywall

### 2.1 Four High-Conversion Paywall Rules

| Rule | Implementation | Friction Solved |
|---|---|---|
| **1. AHA First, Paywall In-Place** | Let visitors complete the free core flow without registering; open an **in-page upgrade modal** right at export/batch/report unlock | Avoids 90% upfront signup abandonment and eliminates full-page redirect drop-offs |
| **2. High-Anchor Annual + One-Time Option** | Default-highlight a ≥50%-off annual tier (shown as effective monthly rate) beside a clean one-time pack | Raises price anchoring while serving B2B buyers who prefer one-off corporate card charges |
| **3. Cancel-Flow Retention** | Wire a 1-step exit reason prompt + temporary 50% retention offer into subscription cancellation | Cuts early churn with minimal engineering cost |
| **4. Day-1 Affiliate Attribution** | Persist `?via=` referral parameters for 30 days into checkout session metadata | Unlocks future 30%–50% commission creator/blogger distribution without rebuilding billing |

### 2.2 Login-Free Checkout Security Rule

When unlocking paid deliverables without heavy user accounts:
- **Never** trust client URL query flags (`?paid=true`) or raw `localStorage` alone;
- Verify every `checkout_session` server-side via edge functions (Cloudflare Pages Functions / Workers) against Stripe/Creem/Paddle before issuing a signed unlock token;
- Send transactional receipts and cart recovery via high-deliverability providers (e.g., Postmark/Resend) with idempotency locks on `(email + plan)` to prevent duplicate emails.

---

## 3. B2B Security Baseline (Passing CTO & Security Buyer Checks)

Enterprise and SMB technical buyers frequently inspect response headers and export safety before entering a card.

**Table 3-1 — Pre-Launch B2B Security Checklist**

| # | Control | Why Buyers Care | Implementation |
|---|---|---|---|
| 1 | **Security Response Headers (`_headers`)** | Security teams scan domains immediately; bare headers kill trust | Auto-generate `_headers` with `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `Referrer-Policy` |
| 2 | **CSV / Excel Formula-Injection Defense** | Uploaded cells starting with `=`, `+`, `-`, `@` can execute in buyers' Excel | Escape dangerous leading characters in every export helper |
| 3 | **Checkout Anti-Abuse Throttling** | Bot spam creating checkout sessions risks gateway suspension | Enforce IP rate limits + Turnstile verification on session-creation endpoints |
| 4 | **Dependency Hygiene & Processing Disclosure** | Buyers need to know if sensitive files stay browser-local | Patch high-severity parser dependencies and state client-only vs. server processing clearly |
| 5 | **Numeric Boundary Guards** | Empty inputs or divide-by-zero render `NaN`/`Infinity` and break trust | Guard all calculator outputs with `Number.isFinite(v)` and explicit fallback messages |

---

## 4. Debugging "Traffic With Zero Sales": Process Funnel Over Aggregate PV

Daily pageviews and aggregate revenue hide *where* buyers get stuck. Instrument process telemetry and review weekly using [`templates/weekly-funnel-review.md`](../templates/weekly-funnel-review.md).

**Figure 3-1 — End-to-End Process Funnel & Fix Mapping**

```mermaid
flowchart LR
    V["1. Landing View<br/>Country x Device"] -->|"High bounce: unclear hero or slow LCP"| A["2. Start Free Tool"]
    A -->|"Crash drop: inspect client_error logs"| B["3. Finish Core Task (AHA)"]
    B -->|"No upgrade click: free tier too wide or weak anchor"| C["4. Open In-Place Paywall"]
    C -->|"Checkout abandon: payment friction or tax clarity"| D["5. Settled Payment"]
```

**Table 4-1 — Funnel Anomalies & Targeted Fixes**

| Funnel Signal | Wrong Guess | Targeted Fix |
|---|---|---|
| **Mobile completion far below desktop** | "Nobody wants the product" | Lazy-load heavy client parser bundles and fix mobile viewport crowding |
| **Spikes in frontend `client_error` logs** | "Traffic quality is bad" | Fix real browser/input edge-case exceptions before changing marketing |
| **JP / EU buyers abandon at checkout** | "Price is too high" | Clarify tax/currency display, local payment methods, and security documentation |
| **High AHA completion, near-zero paywall clicks** | Slash prices blindly | Re-draw free vs. paid boundary around ready-to-submit deliverables that save hours |

---

## 5. Copy-Paste Prompts (2 Units)

### Prompt 1 — Free vs. Paid Boundary Redesign
- **Input**: Feature list + buyer persona + draft pricing.

```text
Act as an indie B2B SaaS pricing & conversion advisor.
Core features: [List]
Target buyer role: [e.g., Japanese SMB IT manager / US compliance lead]
Draft pricing: [Current idea]

Redesign the free/paid split:
1. Which workflow should stay 99% login-free to build SEO/GEO authority and word-of-mouth?
2. At which exact step does the user hit their AHA moment?
3. Which 2–3 high-value deliverables (saving real hours, not artificial annoyance limits) justify a $29–$49 one-time or annual tier?
4. Draft concise copy for an in-place upgrade modal (1-line outcome, anchor comparison, security/privacy proof, clear terms).
```
- **Output**: Practical tier boundary and modal copy.
- **Red Line**: Never cripple the free tool into a broken demo just to force upgrades.

### Prompt 2 — Day-90 Scale-or-Archive Decision Memo
- **Input**: Real 90-day GSC, Bing, funnel, revenue, and hours-spent logs.

```text
Using ONLY the verified 90-day numbers below (mark missing values "Unknown"; never estimate), produce a one-page decision memo:
[Paste verified telemetry]

Include:
1. Fact sheet: impressions, clicks, core tool completions, paywall opens, settled orders, net revenue.
2. Primary bottleneck: single lowest-converting funnel step and its direct evidence.
3. One binding decision (pick exactly one):
   - SCALE (next 10 inner pages/channels + 30-day budget cap)
   - TARGETED FIX (1 upstream bottleneck + 14-day measurement metric)
   - ARCHIVE (leave static site collecting long-tail passively; reallocate 100% of human hours)
```
- **Output**: Unemotional, evidence-driven Day-90 verdict.
- **Red Line**: Archiving a non-converting bet and banking the lessons is a professional win, not a failure.
