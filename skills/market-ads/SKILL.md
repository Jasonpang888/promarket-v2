---
name: market-ads
description: >
  Platform-native ad copy for Meta, Google, LinkedIn, TikTok, and XHS.
  Invoked by `/market ads <product>`. Returns complete ad copy sets.
---

# `/market ads` — Ad Copy Generator

## What This Skill Does

Creates platform-native ad copy for paid campaigns.
Each ad set includes: headlines, body copy, CTA, and audience notes.
Platforms: Meta (FB/IG), Google Search, Google Display, LinkedIn, TikTok, XHS

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — tone and vocabulary
2. `PERSONAS.md` — target audience for each platform
3. `COMPETITOR-ANALYSIS.md` — angles to differentiate
4. `LANDING-CRO.md` — landing page the ad points to

Ask: What is the campaign objective? (Awareness / Leads / Sales / App installs)
Ask: What is the budget range? (To calibrate ambition of recommendations)

### Step 2 — Ad Copy by Platform

#### Meta (Facebook / Instagram)

**Primary Text (125 chars before truncation):**
```
[Hook — problem or desire in first line]
[Value — what they get]
[Proof — number or testimonial fragment]
[CTA]
```

**Headline (27 chars):** [Short, benefit-led]
**Description (27 chars):** [Supporting detail or offer]
**CTA Button:** [Shop Now / Learn More / Sign Up / Get Quote / Book Now]

Deliver 3 complete ad variants (A/B/C) per ad set.

#### Google Search Ads

**Responsive Search Ad (15 headlines + 4 descriptions):**
```
HEADLINES (30 chars each):
H1: [Primary keyword]
H2: [Benefit / USP]
H3: [CTA / offer]
H4: [Social proof — "X Reviews" / "Trusted by X"]
H5: [Urgency / scarcity]
... (×15)

DESCRIPTIONS (90 chars each):
D1: [Problem + solution]
D2: [Key benefit + proof]
D3: [Offer + CTA]
D4: [Trust + guarantee]
```

**Sitelink Extensions:** 4 sitelinks with descriptions
**Callout Extensions:** 6 short callouts
**Structured Snippets:** [type]: value list

#### LinkedIn Ads (B2B focus)

**Single Image Ad:**
- Intro text (150 chars): [Professional hook]
- Headline (70 chars): [Benefit-led]
- Description (70 chars): [Proof or offer]

**Message Ad (InMail):**
- Subject (60 chars)
- Greeting
- Body (500–1,000 chars) — personal, value-first
- CTA button text

#### TikTok Ads (TopView / In-Feed)

Script format (15–60 seconds):
- Hook (0–3s): [Attention grab]
- Problem (3–10s): [Relatable pain]
- Solution (10–45s): [Product/service demo]
- Social proof (45–55s): [Real result]
- CTA (last 5s): [Clear action]

#### XHS (小红书) Ads

Native-style sponsored post:
- Title (20 chars, emoji-rich)
- Body (story format, 600–1,000 chars ZH)
- Image requirements (1:1 or 3:4, lifestyle focus)
- CTA (soft — "了解更多" / "点击预约")

### Step 3 — Ad Rotation Strategy

Deliver 3 creative directions for each platform:
- **Rational:** Feature/benefit led
- **Emotional:** Story/transformation led
- **Social proof:** Testimonial/results led

### Step 4 — Compliance Notes

Flag any claims requiring substantiation:
- "Guaranteed" → needs T&C
- Medical / health claims → disclaimer required
- "#1" / "Best" → requires qualifying statement
- Financial results → "results may vary" required
