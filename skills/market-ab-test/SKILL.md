---
name: market-ab-test
description: >
  A/B test hypothesis generator ranked by expected lift.
  Invoked by `/market ab-test <element>`. Returns prioritised test backlog.
---

# `/market ab-test` — A/B Test Generator

## What This Skill Does

Generates a prioritised backlog of A/B test hypotheses for any page element,
each with a hypothesis, variant description, success metric, sample size estimate,
and expected lift range.

---

## Execution Protocol

### Step 1 — Load Context

1. `LANDING-CRO.md` — known friction points
2. `BRAND-VOICE.md` — copy constraints
3. `PERSONAS.md` — which segment to test with first

Elements that can be tested: headline / CTA / hero image / form / pricing / social proof / navigation / colour / layout / email subject line

### Step 2 — Hypothesis Framework

Every hypothesis follows this structure:

> **If we** [change X] **for** [audience segment] **then** [metric] **will** [direction] **because** [reason based on evidence or psychology principle].

### Step 3 — Test Prioritisation Matrix

Score each test on ICE framework:
- **I**mpact: Expected conversion lift (1–10)
- **C**onfidence: Evidence strength for this hypothesis (1–10)
- **E**ase: Development effort required (1=hard, 10=easy)

ICE Score = (I + C + E) / 3. Run highest ICE first.

### Step 4 — Test Backlog Template

For each test:

```
TEST [N] — [Element]
ICE Score: [X.X] | Effort: [Low/Med/High] | Duration: [X weeks]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
HYPOTHESIS:
If we [change] for [segment] then [metric] will [direction] because [reason].

CURRENT (Control):
[exact current copy/element]

VARIANT:
[exact proposed change]

PRIMARY METRIC: [e.g., CTA click-through rate]
SECONDARY METRICS: [e.g., scroll depth, bounce rate]
MINIMUM DETECTABLE EFFECT: [e.g., 10% relative lift]
REQUIRED SAMPLE SIZE: [calculated or estimated]
TEST DURATION: [weeks at estimated traffic]

PSYCHOLOGY PRINCIPLE: [e.g., social proof, loss aversion, curiosity gap]
EVIDENCE: [page observation or industry benchmark that supports this test]

WINNING CRITERIA: [metric threshold to call a winner]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Step 5 — Standard Test Backlog by Element

**Headlines (avg lift potential: 10–40%)**
- Benefit-led vs. feature-led headline
- Question vs. statement headline
- Specific number vs. vague claim ("3X faster" vs. "significantly faster")
- First-person vs. second-person ("Get your…" vs. "Get my…")

**CTA Buttons (avg lift: 5–25%)**
- Verb change ("Start" vs. "Get" vs. "Try")
- Specificity ("Get My Free Report" vs. "Download")
- Colour contrast (current vs. high-contrast alternative)
- Size (current vs. 20% larger)

**Social Proof (avg lift: 10–30%)**
- Generic testimonial vs. specific-result testimonial
- Star rating placement (above vs. below fold)
- Number of reviews shown (3 vs. 6 vs. 9)
- Logo grid vs. testimonial carousel

**Forms (avg lift: 5–30%)**
- 3-field vs. 5-field form
- Single-step vs. multi-step form
- Label inside field vs. above field
- Submit button copy ("Submit" vs. "Get My Quote")

### Step 6 — Sample Size Calculator

```
n = (Z_α/2 + Z_β)² × (p1(1-p1) + p2(1-p2)) / (p1-p2)²

Where:
p1 = current conversion rate
p2 = expected conversion rate (p1 × 1.10 for 10% lift)
Z_α/2 = 1.96 (95% confidence)
Z_β = 0.84 (80% power)
```

Estimate weeks to significance = n / (weekly_visitors × 0.5 [split traffic])
