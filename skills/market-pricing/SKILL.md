---
name: market-pricing
description: >
  Pricing page teardown and restructure recommendation using psychology and competitive data.
  Invoked by `/market pricing <url>`. Returns analysis + redesigned pricing structure.
---

# `/market pricing` — Pricing Page Teardown

## What This Skill Does

Analyses an existing pricing page for conversion killers and psychological friction,
then recommends a restructured pricing architecture with copy.

---

## Execution Protocol

### Step 1 — Extract Current Pricing

```bash
python3 scripts/analyze_page.py <url>
```

Document:
- Number of plans
- Plan names and prices
- Feature comparison method (table / list / bullets)
- Most popular / recommended plan highlighted?
- Annual vs monthly toggle present?
- FAQ on pricing page?
- Money-back guarantee?
- Enterprise/custom option?

Load `COMPETITOR-ANALYSIS.md` for pricing benchmark.

### Step 2 — Pricing Psychology Audit

Score each principle 0–5:

**Anchoring (15 pts)**
- [ ] Highest price shown first (left to right)?
- [ ] Original price crossed out (if discounting)?
- [ ] Annual savings prominently shown?

**Decoy Effect (10 pts)**
- [ ] 3 plans presented (not 2, not 4+)?
- [ ] Middle plan designed to look most valuable?
- [ ] Middle plan highlighted / "Most Popular"?

**Loss Aversion (10 pts)**
- [ ] Free trial / freemium as hook?
- [ ] "Cancel anytime" stated prominently?
- [ ] Money-back guarantee with specific days?

**Simplicity (15 pts)**
- [ ] Plan names self-explanatory (not "Pro/Plus/Elite")?
- [ ] Feature list under 8 items per plan?
- [ ] Value metric clear (per user / per month / per project)?
- [ ] No confusing asterisks or footnotes?

**Social Proof (10 pts)**
- [ ] Customer count / ARR / company logos near pricing?
- [ ] Testimonials on pricing page?
- [ ] "Join X companies" social proof?

**CTA Quality (10 pts)**
- [ ] CTA on each plan unique and specific?
- [ ] Primary plan CTA most visually prominent?
- [ ] Free trial CTA reduces risk?

### Step 3 — Restructure Recommendations

Recommend:
1. Optimal number of plans for business type
2. Plan naming (outcome-based: "Starter" → "Launch" / "Scale" / "Dominate")
3. Decoy plan construction
4. Feature allocation across tiers
5. Pricing copy rewrites
6. FAQ to add to page

### Step 4 — Output

```markdown
# Pricing Page Audit — [URL]
**Date:** [YYYY-MM-DD]  **Score:** [XX/70]

## Current Pricing Structure
[table of current plans]

## Psychology Score
[section-by-section breakdown]

## Critical Conversion Killers
1. [issue + why it costs sales + fix]

## Recommended Pricing Architecture
[new plan structure with names, prices, features]

## Rewritten Plan Copy
[headline, subheadline, feature bullets, CTA for each plan]

## FAQ Recommendations
[5 pricing FAQ Q&As to add]

## A/B Tests to Run
[3 pricing tests ranked by expected lift]
```
