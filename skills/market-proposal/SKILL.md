---
name: market-proposal
description: >
  Client proposal and SOW with pricing tiers.
  Invoked by `/market proposal <client>`. Produces PROPOSAL.md.
---

# `/market proposal` — Client Proposal Generator

## What This Skill Does

Creates a professional marketing agency proposal with executive summary,
scope of work, deliverables, pricing, timeline, and T&C.
Output: `PROPOSAL.md`

---

## Execution Protocol

### Step 1 — Load Context

Load all available audit artifacts from the project root:
- `MARKETING-AUDIT.md` — audit findings to reference
- `COMPETITOR-ANALYSIS.md` — competitive context
- `LANDING-CRO.md` / `SEO-AUDIT.md` — specific findings

Ask:
- Client name and industry?
- Main pain points to address?
- Proposed engagement type (retainer / project / audit)?
- Monthly budget range?

### Step 2 — Proposal Structure

```markdown
# Marketing Proposal for [Client Name]
**Prepared by:** [Agency/Consultant Name]
**Date:** [YYYY-MM-DD]
**Valid until:** [Date + 30 days]

---

## Executive Summary

[2–3 paragraphs max. State the problem → your recommended approach → expected outcome.
Reference 1–2 specific findings from the audit to show you've done your homework.]

---

## Situation Analysis

### Current State
[What you found in the audit — top 3 issues with evidence]

### Opportunity
[What improvement looks like — specific, measurable targets]

### Approach
[Why your methodology works — brief, confident, not salesy]

---

## Scope of Work

### Deliverables

| # | Deliverable | Format | Delivery Date |
|---|---|---|---|
| 1 | [e.g., Full marketing audit] | MARKETING-AUDIT.md + PDF | Week 1 |
| 2 | [e.g., Brand voice guide] | BRAND-VOICE.md | Week 2 |
...

### What's Included
[bullet list]

### What's NOT Included
[important exclusions to prevent scope creep]

---

## Investment

### Option A — [Name] (Recommended)
**[MYR/USD X,XXX/month]** — retainer

Includes:
- [deliverable 1]
- [deliverable 2]

### Option B — [Name]
**[MYR/USD X,XXX/month]** — limited scope

### Option C — Project Rate
**[MYR/USD X,XXX] one-time**

[Include value anchoring: "The average client sees X% improvement within Y weeks"]

---

## Timeline

| Week | Milestone | Deliverable |
|---|---|---|
| 1 | Discovery + audit | MARKETING-AUDIT.md |
...

---

## Why Us

[3 reasons — specific to this client's situation, not generic boasting]

---

## Case Study

[Anonymised or named similar client — before → approach → result]

---

## Terms & Conditions

- Payment: [Net 14 / 50% upfront]
- Revisions: [X rounds included]
- IP: [who owns the work]
- Termination: [X days notice]
- Confidentiality: [brief NDA clause]

---

## Next Steps

1. Review proposal and confirm scope
2. Sign letter of engagement
3. Pay deposit to commence
4. Kick-off call scheduled for [date]

[Contact info]
```

### Step 3 — Pricing Benchmarks by Market

| Market | Retainer Range | Audit Rate | Day Rate |
|---|---|---|---|
| Malaysia | MYR 3,000–15,000/mo | MYR 2,000–5,000 | MYR 1,500–3,000 |
| Singapore | SGD 3,000–20,000/mo | SGD 2,500–8,000 | SGD 2,000–4,000 |
| Australia | AUD 3,000–15,000/mo | AUD 2,500–7,000 | AUD 1,500–2,500 |
| US/UK | USD 5,000–25,000/mo | USD 3,000–10,000 | USD 2,000–5,000 |

Adjust for team size, client revenue, and scope complexity.
