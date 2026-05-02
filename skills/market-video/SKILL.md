---
name: market-video
description: >
  Hook, script, and CTA for short-form video (TikTok, Reels, YouTube Shorts).
  Invoked by `/market video <topic>`. Returns complete video script.
---

# `/market video` — Short-Form Video Script

## What This Skill Does

Writes complete short-form video scripts with hook, body, CTA, B-roll notes,
captions, and thumbnail text. Optimised for TikTok, Instagram Reels, YouTube Shorts.

---

## Execution Protocol

### Step 1 — Load Context

1. `BRAND-VOICE.md` — on-screen personality and tone
2. `PERSONAS.md` — who is watching
3. Run `python3 scripts/hook_library.py <topic>` for hook options

Ask: video duration target (15s / 30s / 60s / 90s)?

### Step 2 — Hook Formula Selection

The first 3 seconds determine 70% of completion rate. Choose one hook type:

| Hook Type | Formula | Example |
|---|---|---|
| Contrarian | "Stop doing [common advice]" | "Stop posting every day" |
| Result-first | "I [result] in [timeframe] by doing [thing]" | "I got 10K followers in 30 days by posting less" |
| Question | "Why does [common thing] actually [opposite effect]?" | |
| Curiosity gap | "The reason [X] isn't working for you (and the fix)" | |
| Relatability | "POV: You've been [struggling thing] for [timeframe]" | |
| List | "[N] things I wish I knew about [topic]" | |
| Bold claim | "[Controversial statement]. Here's why." | |

### Step 3 — Script Structure

#### 15-Second Script
```
0–3s: HOOK
3–10s: CORE VALUE (1 tip / 1 insight)
10–13s: PROOF / EXAMPLE
13–15s: CTA
```

#### 30-Second Script
```
0–3s: HOOK
3–8s: PROBLEM (why this matters)
8–22s: SOLUTION (step-by-step or key insight)
22–27s: PROOF
27–30s: CTA
```

#### 60-Second Script
```
0–3s: HOOK
3–10s: PROBLEM + CREDIBILITY
10–45s: SOLUTION (3 steps or insights)
45–55s: PROOF / TRANSFORMATION
55–60s: CTA
```

### Step 4 — Full Script Deliverable

```
TITLE: [Video title for YouTube / TikTok]
HOOK: [exact words for first 3 seconds]

[SCRIPT — broken into 5-second segments with on-screen text notes]

VOICEOVER NOTES:
- Pace: [fast/medium/slow]
- Tone: [energetic/calm/authoritative]
- Key emphasis words: [list]

B-ROLL SUGGESTIONS:
- [0–5s]: [what to show]
- [5–15s]: [what to show]
...

ON-SCREEN TEXT (captions):
[key points to display as text overlays]

THUMBNAIL TEXT: [5–7 words that get clicks]
THUMBNAIL VISUAL: [description of ideal thumbnail]

CTA OPTIONS:
1. "[soft CTA — save/follow]"
2. "[medium CTA — comment]"
3. "[hard CTA — link in bio / DM me]"

HASHTAGS: [10–15 relevant hashtags]
```

### Step 5 — Multi-Language Note

If producing for MY/SG market: offer English + BM or ZH versions.
For XHS: produce in Simplified Chinese with platform-specific emoji density.
