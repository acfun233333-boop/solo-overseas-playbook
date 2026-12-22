# Solo AI Overseas Playbook (04): Reference — Global Payments, MoR Tax, Transactional Email & Risk Compliance

> **Scope**: Cross-stage reference (review thoroughly after receiving your first organic impressions or 18h validation proof, before enabling live billing).  
> **Freshness Notice**: Payment fees, regional tax thresholds, and FX rules change over time. Treat this document as a **2026 operational framework** and verify live terms against official provider docs and qualified tax advisors.

---

## 0. First Principle for Solo Founders: Buy Simplicity Before Optimizing Fees

Many solo builders burn weeks trying to incorporate an offshore entity just to save ~2% on processing fees before crossing $1,000 MRR—only to stall on underwriting or get buried in global sales-tax rules.

**The practical split**:
- **MoR (Merchant of Record — e.g., Paddle / Lemon Squeezy / Creem)**: Acts as the reseller on record, calculates and remits global VAT/Sales Tax, issues compliant invoices, handles frontline chargeback flows, and pays you net settlements. Higher headline fee (~5% + fixed), **zero multi-country tax filing nightmare**.
- **Direct Gateway (e.g., Stripe + registered entity)**: Lower per-transaction fee, but *you* own entity upkeep, regional sales-tax nexus tracking, and full dispute evidence. Best introduced once recurring volume justifies the compliance overhead.

---

## 1. Payment Channel Selection Matrix

**Table 4-1 — Overseas Payment Paths for Solo Founders**

| Path | Illustrative Providers | Global VAT / Sales Tax | Individual Onboarding | Best Stage | Primary Risk / Red Line |
|---|---|---|---|---|---|
| **Merchant of Record (MoR)** | Paddle / Creem / Lemon Squeezy | **Handled by platform** | Depends on provider & country rules | **$0 → $10K MRR validation phase** | Prohibited goods/high-dispute claims get rejected immediately; public Privacy/Terms/Refund pages required |
| **Offshore Entity + Direct Gateway** | US LLC / HK Entity + Stripe | **Seller bears full filing duty** | Requires legal entity + tax IDs | Stable revenue needing custom billing & lower fees | Never borrow someone else's entity; never mix unrelated risky test sites under one payment account |
| **Affiliate Networks** | Impact / PartnerStack / Affonso | Submit valid **W-8BEN** (for non-US individuals) | Commonly supports verified individuals | Early affiliate testing or paying creators | Missing/invalid W-8BEN triggers default **30% US withholding** |

**Figure 4-1 — Payment & Compliance Decision Tree**

```mermaid
flowchart TD
    S["Ready to Enable Live Global Billing"] --> Q1{"Do you already run a compliant<br/>overseas entity + tax filings?"}
    Q1 -->|"No (most solo founders)"| M["Start with an MoR Provider<br/>Offload Global VAT & Sales Tax"]
    Q1 -->|"Yes"| Q2{"Is monthly volume already stable<br/>above $5K–$10K?"}
    Q2 -->|"No"| M
    Q2 -->|"Yes"| ST["Evaluate Direct Stripe<br/>Isolate Risk per Commercial Site"]
    M --> C["Mandatory Pre-Live Gate:<br/>Server-Verified Unlock + Rate Limit + Refund Terms"]
    ST --> C
```

---

## 2. Three Non-Negotiable Settlement & Isolation Rules

| # | Rule | Standard Practice | What Breaks If Ignored |
|---|---|---|---|
| 1 | **Matching Legal Identity & Audit Trail** | Keep payout account, receiving bank, and settlement statements under matching legal ownership; archive invoices and fulfillment logs | Unverifiable inflows trigger bank compliance freezes |
| 2 | **Respect Local FX & Tax Boundaries** | Once revenue becomes recurring business income, transition promptly from ad-hoc personal allowances to compliant business/service-trade settlement | Informal grey-market exchanges create severe account-freeze and legal liability |
| 3 | **Per-Product Risk Isolation** | Give each serious commercial site its own domain, repo, and billing ledger—never bundle 10 experimental sites into one gateway account | One noisy test project spiking disputes can freeze payouts across your winning product |

---

## 3. Transactional Email Hygiene & Chargeback Prevention

Even solid products bleed revenue from two silent operational bugs: **blocked receipt emails** and **preventable chargebacks**.

### 3.1 Preventing Transactional Email Suspensions

| Area | Common Mistake | Hard Fix |
|---|---|---|
| **Provider Separation** | Mixing bulk marketing blasts and payment receipts on the same sender stream | Route **receipts & unlock links** over a dedicated high-reputation transactional provider (e.g., Postmark); isolate promotional mail |
| **Idempotency & Rate Locks** | Cart-recovery scripts re-triggering repeatedly and getting the entire email account banned | Enforce an idempotency lock keyed on **`(email + plan_id + event_type)`** plus a strict cooldown window before sending |
| **DNS Authentication** | Skipping SPF, DKIM, and DMARC so unlock emails land in spam | Verify all three DNS records and confirm inbox placement with live test accounts before launch |

### 3.2 Keeping Chargebacks Below 0.5%

1. **Clear Statement Descriptor**: Show your exact recognizable site/product name on bank statements—never leave opaque default strings.
2. **Explicit Billing Terms**: Clearly label one-time vs. auto-renewing plans, currency, and renewal cadence on both the paywall modal and receipt email.
3. **1-Click Self-Serve Cancel + 50% Retention Flow**: Frustrated subscribers who cannot find the cancel button do not email support—they dispute the charge.
4. **Clear Refund Window (e.g., 7 or 14 days)**: Voluntarily refunding a $29 order costs far less than a $15 chargeback fee plus processor risk strikes.

---

## 4. Copy-Paste Prompts (2 Units)

### Prompt 1 — Pre-Underwriting Compliance Page Audit
- **Input**: Homepage hero, Pricing page, Privacy Policy, Terms of Service, and Refund Policy text.

```text
Act as a payment-gateway underwriting reviewer familiar with Paddle, Creem, and Stripe onboarding rules.
Review the following live copy from my overseas tool site:
[Paste key page sections]

Flag every approval risk:
1. Ambiguous pricing, unverified income claims, or unclear one-time vs. recurring terms.
2. Mismatches or leftover template placeholders across Privacy, Terms, Refund, and Contact pages.
3. Unclear fulfillment descriptions (make sure it is obvious what the buyer immediately receives after paying).
4. Return a prioritized minimal-fix table citing the exact risky sentence and a clean replacement.
```
- **Output**: Prioritized compliance fix list before submitting for merchant approval.
- **Red Line**: Never copy another site's legal pages without replacing every domain, brand name, and support channel.

### Prompt 2 — Login-Free Checkout Webhook & Email Idempotency Review
- **Input**: Checkout session creation endpoint, webhook handler, and email dispatch code.

```text
Review this login-free SaaS billing webhook and transactional email code as a security engineer:
[Paste code]

Audit 5 critical areas:
1. Does paid unlock rely strictly on server-verified checkout session status rather than client URL flags or raw localStorage?
2. Does the webhook verify cryptographic signatures and guard against replay attacks?
3. Are unlock grants and transactional emails idempotent when the same webhook fires twice (no duplicate emails)?
4. Is the checkout-session creation endpoint protected by IP rate limiting or Turnstile anti-abuse checks?
5. Are logs scrubbed of API keys, full secrets, and unnecessary buyer PII?
```
- **Output**: Line-referenced security audit with minimal patches.
- **Red Line**: Always verify both sandbox and a live low-value end-to-end payment before opening traffic.

---

## 5. Five-Minute Pre-Billing Checklist

- [ ] Footer and paywall link to site-specific `Privacy`, `Terms`, `Refund`, and a monitored support channel;
- [ ] Server-side session verification, webhook signature check, and checkout rate limiting are active;
- [ ] Sending domain passes SPF/DKIM/DMARC, with `(email + plan)` idempotency locks on transactional emails;
- [ ] Card statement descriptor matches the site name, and invoice/settlement archival is in place.
