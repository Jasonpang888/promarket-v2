---
name: market-competitors
description: >
  5-competitor positioning matrix with messaging gaps and differentiation opportunities.
  Invoked by `/market competitors <url>`. Produces COMPETITOR-ANALYSIS.md.
---

# `/market competitors` — Competitor Analysis

## What This Skill Does

Identifies top 5 competitors, maps their positioning, pricing, messaging, and strengths/weaknesses,
then surfaces differentiation opportunities for the client.
Output: `COMPETITOR-ANALYSIS.md`

---

## Execution Protocol

### Step 1 — Identify Competitors

```bash
python3 scripts/competitor_scanner.py <url> --count 5
```

Find competitors via:
- "best [service] in [location]" search results
- G2 / Capterra / Clutch / Trustpilot categories
- Similar web / SEMrush overlap (use benchmarks)
- Social listening signals on website

### Step 2 — Competitor Profile (repeat for each)

| Field | Details |
|---|---|
| Name & URL | |
| Founded / Size | |
| Target market | |
| Primary positioning | |
| Pricing model | |
| Price range | |
| Hero headline | [exact quote] |
| Value prop | |
| Top 3 features claimed | |
| Social proof | |
| Weaknesses (public reviews) | |
| Traffic estimate | |
| SEO keywords | |

### Step 3 — Positioning Matrix

Plot all 5 competitors + client on a 2×2 grid:
- X-axis: Price (low → premium)
- Y-axis: Specialisation (generalist → specialist)

Identify white space: positions with no strong competitor.

### Step 4 — Messaging Gap Analysis

| Theme | Client | Comp 1 | Comp 2 | Comp 3 | Comp 4 | Comp 5 |
|---|---|---|---|---|---|---|
| Speed/Fast | | | | | | |
| Trust/Safety | | | | | | |
| Results/ROI | | | | | | |
| Local/Community | | | | | | |
| Expert/Credibility | | | | | | |
| Price/Value | | | | | | |
| [other themes] | | | | | | |

Cells: ✓ (claimed strongly), ~ (mentioned weakly), ✗ (not addressed).
Gaps where client can claim uncrowded positioning.

### Step 5 — Feature Comparison

| Feature | Client | Comp 1 | Comp 2 | Comp 3 | Comp 4 | Comp 5 |
|---|---|---|---|---|---|---|
| [Feature A] | | | | | | |

### Step 6 — Differentiation Recommendations

Based on gaps: 3 positioning angles the client can own.
For each: the claim, the evidence to support it, and the messaging to use.

### Step 7 — Output COMPETITOR-ANALYSIS.md

```markdown
# Competitor Analysis — [Business Name]
**Date:** [YYYY-MM-DD]

## Market Overview
## Competitor Profiles (×5)
## Positioning Matrix
## Messaging Gap Analysis
## Feature Comparison
## Differentiation Opportunities
## Recommended Positioning Statement
```
