# Roadmap (en): Documentation Engineering + 90-Day Operator Checkpoints

> English edition of the dual-track roadmap. Chinese edition: [zh/ROADMAP.md](../zh/ROADMAP.md).

---

## Part 1: Repository Engineering Roadmap

### R0. Current Baseline (v1.0 Complete)

| Component | Status | Scope |
|---|---|---|
| Bilingual Parity | ✅ Complete | Strict `zh/` and `en/` separation; one language per file; identical English numbered filenames across languages |
| Core Framework Docs | ✅ Complete | `00` Overview + `01`–`03` Stage Playbooks with tables, Mermaid diagrams, red/yellow/green rules, and 8 copy-paste prompts |
| Ready Templates | ✅ Complete | `templates/` ships 4 ready files (6D niche CSV, star URL map CSV, 18h cold-start CSV, weekly funnel Markdown) |
| Prompt Compendium | ✅ Complete | `PROMPTS.md` collects every prompt in one copy-paste reference |
| Agent Skill & QA | ✅ Complete | `skills/indie-launch-gate/SKILL.md` + `scripts/validate_repo.py` automated validator |

### R1. Pre-Publish P0 Checklist (Before Pushing Public)

| # | Action | Pass Criterion |
|---|---|---|
| 1 | Add raw desensitized proof screenshots | At least 1 authentic GSC / Bing / checkout screenshot in `assets/` replacing placeholders |
| 2 | Run repository validator | `python scripts/validate_repo.py` exits `0` with zero errors |
| 3 | Set contact channel or enable Issues | Configure Issues / Discussions or add your contact QR with routing keywords |

### R2. Maintenance Iron Laws

1. **One file, one language**: Never mix Chinese and English prose inside chapter files; root `README.md` serves strictly as the bilingual gateway.
2. **Strict parity**: Every numbered chapter added to `zh/` gets an identically named counterpart in `en/`.
3. **Zero hype, zero leaks**: No synthetic "+300%" claims; no unregistered domain lists, private ledgers, or secrets anywhere in git history.

---

## Part 2: 90-Day Operator Checkpoints

```mermaid
flowchart TB
    M1["Day 3 Discovery Gate<br/>1 High-ARPU Pain + 6D Sheet"] --> M2["Day 7 Launch Gate<br/>Single-Entity SSR/SSG + GSC/Bing"]
    M2 --> M3["Day 21 Proof Gate<br/>18h Matched Test + First Impressions"]
    M3 --> M4["Day 45 Revenue Gate<br/>Free Tool + Transparent $20+ Paywall"]
    M4 --> M5["Day 90 Decision Gate<br/>Process Funnel Fix + Scale or Archive"]
```

| Checkpoint | Diagnostic Question | Halt Action If Unmet | Guide |
|---|---|---|---|
| **Day 3** | Are at least 3 competitors visibly charging money, with clear UX or pricing friction? | Discard and rescreen; never drag discovery past Day 3 | [Stage 1](01-stage1-niche-and-entity-site.md) |
| **Day 7** | Does raw `curl` HTML show real `<h1>` and core data tables? Are GSC & Bing wired? | Fix static pre-rendering and crawlability; add zero new pages | [Stage 1](01-stage1-niche-and-entity-site.md) |
| **Day 21** | Did the 18h high-intent test show genuine pull, or did long-tail impressions start? | Trigger WIP Cap halt; revise hook or kill—never start site #2 | [Stage 2](02-stage2-seo-geo-and-cold-start.md) |
| **Day 45** | Does the free AHA moment flow into an in-place paywall with verified webhook & security headers? | Finish billing verification and security baseline before any ad spend | [Stage 3](03-stage3-monetization-and-funnel.md) |
| **Day 90** | Which exact funnel step leaks most? Is there real repeat or paid validation? | Fix the single highest-upstream bottleneck, or archive cleanly and log lessons | [Stage 3](03-stage3-monetization-and-funnel.md) |
