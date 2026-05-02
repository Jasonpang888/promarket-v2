---
name: market-social
description: >
  Multi-platform social media post pack for X, LinkedIn, Instagram, TikTok, Threads, and XHS.
  Invoked by `/market social <topic>`. Returns ready-to-publish posts.
---

# `/market social` — Social Media Content Pack

## What This Skill Does

Creates a full post pack for a topic across all major platforms,
each natively formatted for the platform's algorithm and culture.
Platforms: X (Twitter), LinkedIn, Instagram, TikTok, Threads, 小红书 (XHS)

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — tone, vocabulary, archetype
2. `PERSONAS.md` — audience on each platform
3. `COMPETITOR-ANALYSIS.md` — angles competitors haven't used

Ask what language(s) the posts should be in if not specified.
Run `python3 scripts/social_calendar.py <niche>` for content pillar ideas.

### Step 2 — Platform Profiles

| Platform | Best Format | Optimal Length | Best Time (MY/SGT) | Hashtags |
|---|---|---|---|---|
| X | Hook + thread or one-liner | 280 chars / thread | 8–10am, 7–9pm | 1–3 |
| LinkedIn | Story + insight | 1,200–1,500 chars | Tue–Thu 9–11am | 3–5 |
| Instagram | Caption + CTA | 150 chars visible + long | 11am–1pm, 7–9pm | 20–30 |
| TikTok | Hook-first script | 60–150 words (voiceover) | 7–9pm, 10pm–midnight | 5–10 |
| Threads | Conversational take | 500 chars | 10am–12pm | 0–3 |
| XHS (小红书) | Story + tips list | 800–1,500 chars ZH | 12–2pm, 8–10pm | 5 topics |

### Step 3 — Post Templates

#### X Post
```
[Hook — bold claim, question, or contrarian take]

[Body — 2–4 punchy sentences]

[CTA or conversation opener]

[1–3 hashtags]
```

#### LinkedIn Post
```
[Opening hook — first 2 lines must compel "see more" click]

[Personal story or data point]

[Insight or lesson]

[Practical takeaway — numbered list optional]

[Question to drive comments]

[3–5 hashtags]
```

#### Instagram Caption
```
[Hook — first 125 chars must stand alone]

[Story or value]

[CTA: save / share / comment]

[Hashtag block — 20–30, mix of large and niche]
```

#### TikTok Script
```
HOOK (0–3s): [Attention grab — visual or audio hook]
BODY (3–30s): [Value delivery]
CTA (last 3s): [Action to take]
ON-SCREEN TEXT: [Key points for auto-captions]
TRENDING AUDIO: [Suggest audio style or song category]
```

#### XHS (小红书) Post
```
标题: [emoji-rich, curiosity-driven, 20 chars max]

[Opening: relatable problem or scenario]
[Body: tips in numbered list 1️⃣2️⃣3️⃣]
[Closing: invitation to save or follow]

话题标签: #[topic] #[category] #[location]
```

### Step 4 — Content Calendar Option

If user wants a week's worth of content, generate 7 posts (one per day) using this pillar mix:
- 30% Educational / tips
- 25% Personal story / behind the scenes
- 20% Social proof / case study
- 15% Promotional / offer
- 10% Community / question

### Step 5 — Hashtag Research

For each platform, provide:
- 5 high-volume hashtags (>500K posts)
- 10 mid-range hashtags (10K–500K posts)
- 10 niche hashtags (<10K posts)
