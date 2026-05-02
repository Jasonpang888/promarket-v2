---
name: market-whatsapp
description: >
  WhatsApp broadcast copy and drip sequence for Malaysia/Singapore markets.
  Invoked by `/market whatsapp <goal>`. Returns ready-to-send messages.
---

# `/market whatsapp` — WhatsApp Marketing Copy

## What This Skill Does

Writes WhatsApp broadcast messages and automated drip sequences.
Optimised for Malaysia / Singapore market conventions and WhatsApp Business API constraints.
Goals: lead nurture / appointment reminder / promotion / follow-up / re-engagement

---

## WhatsApp Copy Rules

1. **Character limit:** Aim for < 300 characters for broadcasts (mobile screen = ~200 chars visible without scroll).
2. **No spam triggers:** Avoid ALL CAPS, too many emojis, external links in first message.
3. **Personal opener:** Start with name or "Hi [Name]," — always feels 1-to-1.
4. **One CTA per message:** Reply "YES" / tap link / call number — never multiple asks.
5. **Timing:** Send Tue–Thu, 10am–12pm or 7–9pm (MY/SG timezone UTC+8).
6. **Opt-out:** Include "Reply STOP to unsubscribe" on broadcast #1 and every 3rd message.
7. **Media:** Pair with image or PDF where appropriate — WhatsApp images get 60% higher open rates.

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — warmth level and vocabulary
2. `PERSONAS.md` — who receives this sequence
3. `FUNNEL-ANALYSIS.md` — where this sequence fits

Identify goal: nurture / reminder / promo / follow-up / re-engage

### Step 2 — Sequence Blueprints

#### Lead Nurture (5 messages, Days 0/2/5/9/14)

| Msg | Purpose | Format |
|---|---|---|
| Day 0 | Welcome + quick win | Text + image |
| Day 2 | Educational tip | Text + optional PDF |
| Day 5 | Social proof | Text + before/after image |
| Day 9 | Soft offer | Text + CTA |
| Day 14 | Follow-up offer | Text + urgency |

#### Appointment Reminder (3 messages)
- 24h before: reminder + location/link
- 2h before: "See you soon" + parking/prep tip
- 30min after: "Hope it went well" + booking next

#### Promotion Broadcast (3 messages over 48h)
- Day 1: Announce + benefit
- Day 2: Social proof + FAQ answer
- Day 2 evening: Last chance + CTA

#### Post-Purchase Follow-up (4 messages)
- Day 0: Thank you + what to expect
- Day 3: Check-in + tip for success
- Day 7: Result check-in + upsell if appropriate
- Day 14: Review request

### Step 3 — Message Template

```
MSG [N] — Day [X], [Time] (UTC+8)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Hi [Name]! 👋

[Core message — 2–4 sentences max]

[CTA: one clear action]

[Sender name / business name]
[Optional: STOP to unsubscribe]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MEDIA: [Image description / None]
BUTTON (if API): [Quick reply text]
```

### Step 4 — Language Options

Provide each message in:
- **English** (professional / casual toggle)
- **Bahasa Malaysia** (if requested)
- **中文 Simplified** (if requested — common for MY Chinese community)

Cultural note for MY/SG:
- Mix of English + BM/ZH is acceptable and often feels more natural ("Lah", "Ok lah")
- Food and family references resonate strongly
- Religious sensitivity during Ramadan, CNY, Deepavali — adjust tone and timing

### Step 5 — Deliverability / Policy Notes

Flag any content that may violate WhatsApp Business Policy:
- No gambling, adult content, weapons, misleading claims
- Medical claims must include disclaimer
- Financial offers must state T&C apply
