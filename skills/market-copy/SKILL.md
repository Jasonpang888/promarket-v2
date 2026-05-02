---
name: market-copy
description: >
  Page rewrite in detected brand voice using AIDA/PAS/StoryBrand frameworks.
  Invoked by `/market copy <page-type>`. Returns rewritten copy inline.
---

# `/market copy` — Copy Rewriter

## What This Skill Does

Rewrites any page's copy in the detected brand voice using proven copywriting frameworks.
Page types: homepage, pricing, about, product, service, landing, checkout, email, ad.

---

## Execution Protocol

### Step 1 — Load Context

Priority order:
1. `BRAND-VOICE.md` — voice, archetype, vocabulary
2. `PERSONAS.md` — who we're writing for
3. `LANDING-CRO.md` — known conversion issues
4. Current page content (scraped via `analyze_page.py`)

If no brand voice file exists, infer from existing copy before rewriting.

### Step 2 — Select Framework

| Page Type | Best Framework |
|---|---|
| Homepage | StoryBrand (hero → problem → guide → plan → CTA) |
| Landing page | PAS (Problem → Agitate → Solution) |
| Product page | AIDA (Attention → Interest → Desire → Action) |
| About page | Brand story arc (founder → mission → proof → invitation) |
| Pricing page | Value ladder + objection handling |
| Checkout | Reassurance copy (trust → simplicity → urgency) |
| Email | PAS or PASTOR (Problem → Amplify → Solution → Testimonial → Offer → Response) |
| Ad | Hook → Promise → Proof → CTA |

### Step 3 — Rewrite Rules

1. Never start with "We" — start with "You" or a result.
2. Lead with outcome, not feature: "Get [result] in [timeframe]" not "Our platform has [feature]".
3. One idea per sentence.
4. Active voice, present tense.
5. Use the vocabulary list from BRAND-VOICE.md.
6. Every section must answer: "So what? Why should I care?"
7. CTA must be specific: "[Verb] your [noun]" not "Get started".

### Step 4 — Deliver Rewrite

For each section of the page:
- **BEFORE:** [exact current copy]
- **AFTER:** [rewritten copy in brand voice]
- **Why this works:** [1-line rationale]

Provide 2 variants for the headline and primary CTA.

### Step 5 — SEO Preservation Check

Verify rewritten copy retains:
- Primary keyword in H1
- Secondary keywords naturally distributed
- Meta description updated to match new copy
- Schema markup still accurate

---

## Supported Languages

If user specifies language, write in that language.
Supported: English, 中文 (Simplified), Bahasa Malaysia, Bahasa Indonesia, Thai, Vietnamese.
Flag if brand voice may not translate directly and offer cultural adaptation notes.
