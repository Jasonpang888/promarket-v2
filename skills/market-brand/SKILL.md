---
name: market-brand
description: >
  Brand voice extraction, archetype mapping, and vocabulary guide.
  Invoked by `/market brand <url>`. Produces BRAND-VOICE.md.
---

# `/market brand` — Brand Voice Analysis

## What This Skill Does

Analyses existing content to extract brand voice dimensions, map to a brand archetype,
build a vocabulary guide, and produce a reusable tone-of-voice reference.
Output: `BRAND-VOICE.md` — used by all content generation skills.

---

## Execution Protocol

### Step 1 — Content Extraction

```bash
python3 scripts/analyze_page.py <url>
```

Read: homepage headline, about page, product descriptions, blog posts, social bios, email subject lines (if visible).
Collect minimum 500 words of brand copy.

### Step 2 — Voice Dimension Scoring (0–10 each)

| Dimension | Low (0) | High (10) |
|---|---|---|
| Formality | Casual / conversational | Corporate / formal |
| Energy | Calm / measured | High-energy / urgent |
| Expertise | Accessible / simple | Technical / expert |
| Warmth | Professional / distant | Personal / empathetic |
| Boldness | Cautious / hedged | Confident / direct |
| Playfulness | Serious / functional | Witty / entertaining |

### Step 3 — Brand Archetype Mapping

Match to one primary + one secondary archetype:

| Archetype | Traits | Brands |
|---|---|---|
| The Hero | Courageous, transformative, achievement | Nike, Red Bull |
| The Caregiver | Nurturing, protective, service | Johnson & Johnson, UNICEF |
| The Sage | Knowledge, wisdom, truth | Google, TED |
| The Creator | Innovation, imagination, artistry | Apple, Lego |
| The Innocent | Optimistic, simple, pure | Dove, Coca-Cola |
| The Explorer | Freedom, adventure, discovery | Patagonia, Jeep |
| The Ruler | Order, control, leadership | Mercedes, Rolex |
| The Rebel | Disruption, change, rules-breaking | Harley-Davidson, Virgin |
| The Magician | Transformation, vision, wonder | Disney, Tesla |
| The Lover | Desire, beauty, relationships | Victoria's Secret, Chanel |
| The Jester | Fun, humour, lightness | Old Spice, Wendy's |
| The Everyman | Belonging, reliability, community | IKEA, Airbnb |

### Step 4 — Vocabulary Guide

**Use these words:** [list 20 brand-aligned words from existing copy]
**Avoid these words:** [list 10 off-brand words]
**Signature phrases:** [3–5 recurring phrases or constructs]
**Emoji style:** [never / sparingly / frequently — and which ones]

### Step 5 — Output BRAND-VOICE.md

```markdown
# Brand Voice Guide — [Business Name]
**URL:** [url]  **Date:** [YYYY-MM-DD]

## Voice Dimensions
| Dimension | Score | Description |
|---|---|---|
| Formality | X/10 | [1-line description] |
...

## Brand Archetype
**Primary:** [Archetype] — [why]
**Secondary:** [Archetype] — [why]

## Tone in Different Contexts
| Context | Tone Shift | Example |
|---|---|---|
| Marketing copy | [description] | [example sentence] |
| Customer support | [description] | [example sentence] |
| Social media | [description] | [example sentence] |
| Error messages | [description] | [example sentence] |

## Vocabulary Guide
**Do use:** [word list]
**Avoid:** [word list]
**Signature phrases:** [list]

## Sample Copy in Brand Voice
[3 example paragraphs demonstrating the voice]

## Anti-Examples
[3 before/after rewrites showing off-brand vs. on-brand]
```
