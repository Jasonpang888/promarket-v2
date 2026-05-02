---
name: market-landing
description: >
  Conversion rate analysis of a landing page.
  Invoked by `/market landing <url>`. Produces LANDING-CRO.md.
---

# `/market landing` — Landing Page CRO Audit

## What This Skill Does

Analyses a landing page for conversion rate optimisation (CRO) opportunities.
Examines hero, value prop, social proof, CTA, form friction, trust signals, and mobile UX.
Output: `LANDING-CRO.md`

---

## Execution Protocol

### Step 1 — Extract Page Data

```bash
python3 scripts/analyze_page.py <url>
```

Read existing `BRAND-VOICE.md` and `PERSONAS.md` if present — align analysis with known audience.

### Step 2 — CRO Checklist (score each 0–10)

**Above the Fold (25 pts)**
- [ ] Headline clarity — does it state who this is for + what they get?
- [ ] Subheadline supports or expands headline?
- [ ] Primary CTA visible without scroll?
- [ ] Hero image/video relevant and fast-loading?
- [ ] Value prop communicates outcome, not feature?

**Social Proof (20 pts)**
- [ ] Testimonials with name, photo, company, specific result?
- [ ] Star ratings / review count visible?
- [ ] Client logos / media mentions?
- [ ] Case study or before/after?
- [ ] Review recency (within 12 months)?

**CTA & Forms (20 pts)**
- [ ] CTA copy is specific (not "Submit" or "Click here")?
- [ ] CTA button contrast passes WCAG AA?
- [ ] Form field count minimised?
- [ ] Error messages helpful and inline?
- [ ] Mobile keyboard triggers correctly (email → email keyboard)?

**Trust & Objection Handling (20 pts)**
- [ ] Money-back / free trial guarantee visible?
- [ ] Privacy statement near form?
- [ ] Security badges (SSL, payment logos) present?
- [ ] FAQ addresses top 3 objections?
- [ ] Contact info / live chat visible?

**Page Performance (15 pts)**
- [ ] LCP < 2.5s?
- [ ] CLS < 0.1?
- [ ] No intrusive pop-ups on load?
- [ ] Mobile layout intact?
- [ ] No broken images or links?

### Step 3 — Rewrite Hero Section

Using detected brand voice, produce:
- Rewritten headline (A/B variant A + B)
- Rewritten subheadline
- Rewritten CTA button copy (3 variants)

### Step 4 — Output LANDING-CRO.md

```markdown
# Landing Page CRO Audit — [URL]
**Date:** [YYYY-MM-DD]  **CRO Score:** [XX/100]

## Score Breakdown
| Section | Score | Max |
|---|---|---|
| Above the Fold | X | 25 |
| Social Proof | X | 20 |
| CTA & Forms | X | 20 |
| Trust Signals | X | 20 |
| Performance | X | 15 |
| **Total** | **XX** | **100** |

## Critical Issues (fix within 7 days)
1. [issue + evidence + fix]

## Rewritten Hero Section
**Current:** "[exact current headline]"
**Variant A:** "[rewrite]"
**Variant B:** "[rewrite]"

**Current CTA:** "[text]"
**CTA Options:** "[option1]" / "[option2]" / "[option3]"

## Full Findings
[section-by-section detail]

## A/B Test Recommendations
[top 3 tests ranked by expected lift]
```
