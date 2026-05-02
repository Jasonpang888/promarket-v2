---
name: market-audit
description: >
  Full 8-dimension marketing audit with 8 parallel subagents.
  Invoked by `/market audit <url>`. Produces MARKETING-AUDIT.md.
---

# `/market audit` — Full Marketing Audit

## What This Skill Does

Runs a comprehensive 8-dimension audit of any URL using 8 parallel specialist subagents.
Each subagent scores one dimension independently; results are merged into a composite score.
Output: `MARKETING-AUDIT.md` saved to project root.

---

## Execution Protocol

### Step 1 — Pre-flight

1. Check project root for existing artifacts (`BRAND-VOICE.md`, `SEO-AUDIT.md`, `COMPETITOR-ANALYSIS.md`). Load any that exist — do not re-analyse what is already captured.
2. Run the page analyser:
   ```
   python3 scripts/analyze_page.py <url>
   ```
3. Detect business type (SaaS/E-commerce/Agency/Local/Healthcare/Creator/Marketplace/D2C).
4. Adjust dimension weights if business type warrants it (e.g., Local → boost Localisation to 15%).

### Step 2 — Spawn 8 Parallel Subagents

| Agent File | Dimension | Weight |
|---|---|---|
| `agents/market-content.md` | Content & Messaging | 20% |
| `agents/market-conversion.md` | Conversion Optimization | 18% |
| `agents/market-technical.md` | SEO & Discoverability | 15% |
| `agents/market-geo.md` | AI Search (GEO) | 12% |
| `agents/market-competitive.md` | Competitive Positioning | 12% |
| `agents/market-brand.md` | Brand & Trust | 8% |
| `agents/market-growth.md` | Growth & Acquisition | 8% |
| `agents/market-localisation.md` | Localisation & Market Fit | 7% |

Each subagent returns:
- Raw score 0–100
- Top 3 findings (with exact quotes from page)
- Top 3 recommendations with revenue_impact estimate

### Step 3 — Merge & Score

```
composite = Σ (dimension_score × weight)
grade = lookup(composite)  # A+/A/B+/B/C+/C/D/F
```

### Step 4 — Impact Ranking

Sort all findings across all dimensions by:
```
revenue_impact = monthly_visitors × expected_CR_lift_% × ARPU
```
If traffic unknown, estimate from Similarweb benchmarks. Flag all assumptions.

### Step 5 — Output

Write `MARKETING-AUDIT.md` with this exact structure:

---

## Output Template: MARKETING-AUDIT.md

```markdown
# Marketing Audit — [Business Name]
**URL:** [url]  **Date:** [YYYY-MM-DD]  **Type:** [business type]

---

## Composite Score: [XX/100] — Grade [X]

| Dimension | Score | Weight | Weighted |
|---|---|---|---|
| Content & Messaging | XX | 20% | XX |
| Conversion Optimization | XX | 18% | XX |
| SEO & Discoverability | XX | 15% | XX |
| AI Search (GEO) | XX | 12% | XX |
| Competitive Positioning | XX | 12% | XX |
| Brand & Trust | XX | 8% | XX |
| Growth & Acquisition | XX | 8% | XX |
| Localisation & Market Fit | XX | 7% | XX |
| **TOTAL** | — | 100% | **XX** |

---

## Top 5 Revenue Opportunities

| # | Finding | Dimension | Est. Revenue Impact/mo | Effort |
|---|---|---|---|---|
| 1 | [specific finding with page quote] | Content | $X,XXX | Low |
...

---

## Dimension Findings

### Content & Messaging [XX/100]
**Strengths:**
- [exact quote or element observed]

**Issues:**
- [exact issue with page evidence]

**Quick Wins:**
1. [specific rewrite/action]
2. [specific rewrite/action]

### [repeat for all 8 dimensions]

---

## 30-Day Action Plan

| Week | Priority | Action | Owner | Expected Lift |
|---|---|---|---|---|
| 1 | Critical | [action] | Marketing | +X% CR |
...

---

## Assumptions & Caveats
- Traffic estimate: [source/method]
- ARPU estimate: [source]
```

---

## Rules

1. Quote exact strings from the page — never invent evidence.
2. Every recommendation must name the specific page element to change.
3. Revenue impact must show the formula inputs, even if estimated.
4. Score honestly — inflated scores help no one.
5. If a dimension cannot be assessed (e.g., no page access), score it 0 and explain why.
