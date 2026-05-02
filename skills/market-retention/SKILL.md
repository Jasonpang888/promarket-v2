---
name: market-retention
description: >
  Churn driver analysis and full lifecycle marketing plan.
  Invoked by `/market retention <url or product>`. Produces RETENTION-PLAN.md.
---

# `/market retention` — Retention & Lifecycle Marketing

## What This Skill Does

Identifies likely churn drivers and produces a lifecycle marketing plan
with triggered campaigns, success milestones, and re-engagement sequences.
Output: `RETENTION-PLAN.md`

---

## Execution Protocol

### Step 1 — Load Context

1. `FUNNEL-ANALYSIS.md` — post-conversion journey
2. `PERSONAS.md` — which segments churn most
3. `EMAILS.md` / existing email sequences — avoid duplication

```bash
python3 scripts/analyze_page.py <url>
```

Collect: pricing page, cancellation flow (if visible), support docs, product features.

### Step 2 — Churn Driver Framework

Identify likely churn reasons by business type:

**SaaS:**
- Time-to-value too long (> 7 days to first win)
- Feature confusion / onboarding friction
- Price perceived as too high vs. value delivered
- Competitor switch
- Budget cuts

**E-commerce:**
- Post-purchase remorse
- Shipping issues / delays
- Product didn't meet expectations
- No reason to return (one-time purchase product)
- Better deal found elsewhere

**Services / Clinics:**
- No follow-up after first visit
- Price sensitivity
- Results not communicated / celebrated
- Inconvenient booking / reminder friction

**Subscription / Membership:**
- Forgot they subscribed
- Not using enough to justify cost
- Life change (moved, job change)

### Step 3 — Lifecycle Marketing Map

Plot all customer touchpoints from purchase to 12 months:

| Day | Touchpoint | Channel | Goal | Message Type |
|---|---|---|---|---|
| 0 | Purchase | Email | Celebrate + set expectations | Welcome |
| 1 | Onboarding | Email + WhatsApp | Quick win | Tutorial |
| 3 | Check-in | Email | Remove obstacles | Support offer |
| 7 | Milestone | Email | Celebrate first result | Social proof |
| 14 | Habit formation | Email | Build routine | Tip |
| 30 | Review request | WhatsApp | Capture NPS | Feedback |
| 45 | Upsell | Email | Expand account | Offer |
| 60 | Re-engagement | Email | Catch sliding usage | Win-back |
| 90 | Loyalty | Email + WhatsApp | Referral ask | Reward |

### Step 4 — Churn Prediction Signals

List 5 behavioural signals that predict churn (30 days before it happens):
1. [signal] → [intervention]
2. [signal] → [intervention]
...

### Step 5 — Win-Back Campaign

3-email sequence for recently churned customers:
- Email 1 (Day 0): "We noticed you left" — acknowledge + ask why
- Email 2 (Day 7): "Here's what's new" — product improvements
- Email 3 (Day 21): "Come back" — offer + deadline

### Step 6 — Output RETENTION-PLAN.md

```markdown
# Retention & Lifecycle Plan — [Product/Business]
**Date:** [YYYY-MM-DD]

## Estimated Churn Rate (baseline assumption)
## Top 5 Churn Drivers
## Lifecycle Marketing Map (12-month)
## Churn Prediction Signals + Interventions
## Win-Back Campaign (3 emails)
## NPS / Feedback Loop Design
## Retention KPI Dashboard
## 30-Day Quick Wins
```
