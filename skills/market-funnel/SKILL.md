---
name: market-funnel
description: >
  End-to-end funnel mapping with GA4 event spec.
  Invoked by `/market funnel <url>`. Produces FUNNEL-ANALYSIS.md.
---

# `/market funnel` — Funnel Analysis

## What This Skill Does

Maps the full customer journey from first touch to conversion, identifies drop-off points,
and produces a GA4 event tracking specification.
Output: `FUNNEL-ANALYSIS.md`

---

## Execution Protocol

### Step 1 — Map the Funnel

Identify all funnel stages from the website:

| Stage | Page/Step | Goal | Current CTA |
|---|---|---|---|
| Awareness | [homepage/blog/ad] | Generate interest | |
| Consideration | [pricing/features] | Build intent | |
| Decision | [landing/demo/trial] | Convert | |
| Onboarding | [welcome/confirm] | Activate | |
| Retention | [dashboard/email] | Return | |
| Referral | [share/invite] | Expand | |

### Step 2 — Identify Friction Points

For each transition between stages, score friction 1–5:
- Is the next step obvious?
- Is the CTA clear?
- Is there unnecessary data collection?
- Is the page load fast enough?
- Are trust signals present before the ask?

### Step 3 — Drop-off Analysis

Without access to actual analytics, estimate likely drop-off based on:
- Industry benchmarks (e.g., SaaS trial-to-paid: 15–25%)
- Page design signals
- Form field count
- Social proof quality

Produce estimated funnel visualisation:
```
Visitors (100%) → Landing (40%) → Sign-up (15%) → Activation (8%) → Paid (3%)
                  ↓60% drop       ↓25% drop        ↓7% drop        ↓5% drop
                  [reason]        [reason]         [reason]        [reason]
```

### Step 4 — GA4 Event Specification

| Event Name | Trigger | Parameters |
|---|---|---|
| `page_view` | Every page | page_title, page_location |
| `cta_click` | CTA button click | cta_text, cta_location, page |
| `form_start` | First form field focus | form_name, form_id |
| `form_submit` | Form submission | form_name, value |
| `scroll_depth` | 25/50/75/90% scroll | percent_scrolled, page |
| `video_play` | Video play | video_title, video_duration |
| `lead_capture` | Email submitted | source, medium, campaign |
| `trial_start` | Trial initiated | plan, source |
| `purchase` | Payment complete | value, currency, items |

### Step 5 — Output FUNNEL-ANALYSIS.md

```markdown
# Funnel Analysis — [URL]
**Date:** [YYYY-MM-DD]

## Funnel Map
[ASCII funnel with conversion rates]

## Friction Heatmap
[stage-by-stage friction scores]

## Top 3 Drop-off Points
1. [stage]: [reason] → [fix]

## GA4 Event Tracking Spec
[full table]

## Recommended Funnel Experiments
[prioritised test list]

## Benchmark Comparison
[industry CR benchmarks vs. estimated current]
```
