---
name: market-launch
description: >
  4-week product/service launch plan with channel calendar and copy.
  Invoked by `/market launch <product>`. Produces LAUNCH-PLAN.md.
---

# `/market launch` — Launch Plan

## What This Skill Does

Creates a 4-week go-to-market launch plan with day-by-day calendar,
channel assignments, copy snippets, and pre/during/post-launch phases.
Output: `LAUNCH-PLAN.md`

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — messaging tone
2. `PERSONAS.md` — primary launch audience
3. `COMPETITOR-ANALYSIS.md` — differentiation angle
4. `RETENTION-PLAN.md` — post-launch lifecycle plan

Ask: What is the product/service? Launch date? Budget range? Team size?

### Step 2 — Launch Architecture

```
WEEK -2 (Pre-Launch Warm-Up)
  Goal: Build anticipation, grow warm audience
  
WEEK -1 (Pre-Launch Intensify)
  Goal: Social proof, countdown, early access

WEEK 1 (Launch Week)
  Goal: Maximum conversion velocity

WEEK 2 (Post-Launch Sustain)
  Goal: Capture late buyers, activate referrals
```

### Step 3 — Day-by-Day Calendar

| Day | Phase | Channel | Action | Copy Snippet | Metric |
|---|---|---|---|---|---|
| -14 | Warm-up | Email | Announce "something coming" | [snippet] | Open rate |
| -13 | Warm-up | Social | Tease post | [snippet] | Reach |
| -12 | Warm-up | WhatsApp | VIP early access broadcast | [snippet] | Replies |
| ... | | | | | |
| 0 | Launch | All | Launch email + social blitz | [snippet] | Sales |
| 1 | Launch | Email | FAQ email | [snippet] | Clicks |
| 2 | Launch | Social | Customer testimonial | [snippet] | Shares |
| 3 | Launch | Email | Last chance (if limited) | [snippet] | Sales |
| 7 | Post | Email | Thank you + what's next | [snippet] | NPS |
| 14 | Post | WhatsApp | Referral ask | [snippet] | Referrals |

### Step 4 — Launch Metrics Dashboard

| Metric | Target | Actual | Notes |
|---|---|---|---|
| Email open rate | 35%+ | | |
| Email click rate | 4%+ | | |
| Landing page CR | 5%+ | | |
| Social reach | [X] | | |
| Sales Day 1 | [X] | | |
| Sales Week 1 | [X] | | |
| Refund rate | <5% | | |

### Step 5 — Launch Email Sequence

Produce 5 launch emails (in brand voice):
1. "It's coming" teaser
2. "Early access" for VIPs
3. Launch day announcement
4. FAQ / objection handler
5. Last chance (if offer is time-limited)

### Step 6 — Output LAUNCH-PLAN.md

```markdown
# Launch Plan — [Product Name]
**Launch Date:** [YYYY-MM-DD]

## Launch Overview
## Week-by-Week Strategy
## Day-by-Day Calendar
## Channel Allocation
## Copy Snippets (per channel)
## Launch Email Sequence
## Success Metrics
## Risk Mitigation
## Post-Launch Plan
```
