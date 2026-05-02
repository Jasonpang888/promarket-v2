---
name: market-persona
description: >
  ICP (Ideal Customer Profile) persona builder with psychographics.
  Invoked by `/market persona <url or niche>`. Produces PERSONAS.md.
---

# `/market persona` — Persona Builder

## What This Skill Does

Builds 3–4 detailed ICP personas with psychographics, pain points, buying triggers,
and content preferences. Used by all content generation skills to target the right audience.
Output: `PERSONAS.md`

---

## Execution Protocol

### Step 1 — Research

```bash
python3 scripts/persona_builder.py <niche> --market MY|SG|CN|US
python3 scripts/analyze_page.py <url>  # if URL provided
```

Load `BRAND-VOICE.md` and `COMPETITOR-ANALYSIS.md` if present.

### Step 2 — Identify Persona Segments

From website copy, testimonials, case studies, and pricing tiers, identify 3–4 distinct customer segments.
Name each persona with a real-sounding name + title.

### Step 3 — Persona Template (repeat for each)

```markdown
## Persona [N]: [Name], [Title]

**Demographics**
- Age: [range]
- Location: [city/region]
- Income: [range]
- Education: [level]
- Industry: [sector]

**Psychographics**
- Values: [3 core values]
- Identity: [how they see themselves]
- Aspirations: [what they want to become/achieve]
- Fears: [what keeps them up at night]

**Pain Points** (ranked by intensity)
1. [specific pain — not generic]
2. [specific pain]
3. [specific pain]

**Buying Triggers**
- Immediate trigger: [what causes them to search for a solution NOW]
- Emotional driver: [underlying emotion fuelling the purchase]
- Rational justification: [how they justify the spend to themselves/boss]

**Objections**
1. "[exact objection they'd voice]" → Counter: [response]
2. "[objection]" → Counter: [response]
3. "[objection]" → Counter: [response]

**Content Preferences**
- Format: [video / long-form / infographic / podcast]
- Platform: [Instagram / LinkedIn / YouTube / WhatsApp / XHS]
- Tone: [casual / professional / expert]
- Posting time: [when they're online]

**Customer Journey**
- Awareness: [where they first hear about solutions]
- Research: [how they evaluate options]
- Decision: [what tips them over the edge]
- Success metric: [how they measure ROI]

**Sample Quote**
"[authentic-sounding quote in their voice expressing their core pain]"

**Messaging That Works**
- Headline: "[headline tailored to this persona]"
- Email subject: "[subject line that gets opens]"
- CTA: "[CTA that resonates]"
```

### Step 4 — Persona Matrix

| Attribute | [Persona 1] | [Persona 2] | [Persona 3] |
|---|---|---|---|
| Primary pain | | | |
| Price sensitivity | Low/Med/High | | |
| Decision speed | Fast/Med/Slow | | |
| Best channel | | | |
| Content format | | | |

### Step 5 — Output PERSONAS.md

Structure: intro → 3–4 full persona profiles → matrix → "How to use these personas" section.
