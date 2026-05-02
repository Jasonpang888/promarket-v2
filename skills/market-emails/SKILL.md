---
name: market-emails
description: >
  Email sequence writer for welcome, nurture, launch, cold, abandon, and re-engage flows.
  Invoked by `/market emails <type>`. Returns full sequence inline.
---

# `/market emails` — Email Sequence Writer

## What This Skill Does

Writes complete email sequences for any funnel stage.
Each email includes: subject line (3 variants), preview text, body, CTA, and send timing.
Sequence types: welcome / nurture / launch / cold / abandon / reengage

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — tone and vocabulary
2. `PERSONAS.md` — who receives this sequence
3. `FUNNEL-ANALYSIS.md` — where this sequence fits
4. `RETENTION-PLAN.md` — for reengage sequences

Ask the user which persona segment to target if PERSONAS.md has multiple.

### Step 2 — Sequence Blueprints

#### Welcome Sequence (5 emails, Days 0/1/3/7/14)
| Email | Goal | Framework |
|---|---|---|
| Day 0 | Deliver promise, set expectations | Gratitude → Value → Next step |
| Day 1 | Introduce brand story | Founder story → Mission → Social proof |
| Day 3 | Educate on core value | Teach 1 thing → Soft CTA |
| Day 7 | Build desire | Case study → Transformation story → CTA |
| Day 14 | Convert | Offer → Urgency → Guarantee |

#### Nurture Sequence (7 emails, weekly)
Focus: education → trust → authority. No hard sells until email 5+.

#### Launch Sequence (9 emails over 10 days)
| Phase | Emails | Focus |
|---|---|---|
| Pre-launch | 1–3 | Build anticipation, social proof |
| Open cart | 4–6 | Value, bonuses, FAQ |
| Close cart | 7–9 | Urgency, scarcity, last chance |

#### Cold Outreach (5 emails)
| Email | Subject style | Content |
|---|---|---|
| 1 | Personalised observation | Value-first, no ask |
| 2 | Follow-up + resource | Give before asking |
| 3 | Case study | Proof relevant to their industry |
| 4 | Direct ask | One clear CTA |
| 5 | Break-up | Permission to close loop |

#### Abandoned Cart (3 emails, Hours 1/24/72)
Recover lost sales with: reminder → social proof → offer/urgency.

#### Re-engage (4 emails, Days 0/7/14/21)
Win back inactive subscribers: curiosity → value → offer → goodbye.

### Step 3 — Email Template

For each email in the sequence:

```
EMAIL [N] — [Day/Hour]
━━━━━━━━━━━━━━━━━━━━━━━━━━━
Subject A: [option]
Subject B: [option]
Subject C: [option]
Preview text: [90 chars max]

---

[Greeting], [First Name],

[Body — plain conversational prose, 150–300 words]

[CTA Button text]: [URL or placeholder]

[Sign-off],
[Sender name]

P.S. [Power PS — often the most-read part]
━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Step 4 — Subject Line Rules

- Under 50 characters (mobile-first)
- No spam trigger words (free, guaranteed, !!!, ALL CAPS)
- 3 variants per email: curiosity / benefit / question
- Preview text must complement, not repeat the subject

### Step 5 — Deliverability Notes

Flag any words/phrases that may trigger spam filters.
Recommend plain-text version for cold outreach.
Suggest send times for the target market's timezone.
