# ProMarket v2 — Marketing Intelligence Plugin for Claude Code

A full-stack marketing intelligence platform delivered as a Claude Code plugin.
Run complete marketing audits, generate content, and produce client-ready reports — all from your terminal.

---

## What's Inside

| Component | Count | Description |
|---|---|---|
| Commands | 21 | `/market` subcommands for every marketing need |
| Specialist skills | 21 | One SKILL.md per command with full protocols |
| Parallel audit agents | 8 | Independent agents for 8-dimension audit |
| Python scripts | 9 | Data extraction, analysis, and report generation |
| Languages supported | 6 | EN / 中文 / Bahasa MY / Bahasa ID / Thai / Vietnamese |

---

## Quick Install

```bash
git clone https://github.com/jasonpang888/promarket-v2
cd promarket-v2
bash install.sh
```

Then in Claude Code:

```
/market audit https://yourbusiness.com
```

---

## Command Reference

### Core Audits

| Command | Output |
|---|---|
| `/market audit <url>` | Full 8-dimension audit with 8 parallel agents → `MARKETING-AUDIT.md` |
| `/market landing <url>` | CRO analysis → `LANDING-CRO.md` |
| `/market seo <url>` | On-page + technical + GEO → `SEO-AUDIT.md` |
| `/market local <url or biz>` | Local SEO + GBP audit → `LOCAL-SEO.md` |
| `/market ai-search <url>` | AI search readiness → `GEO-AUDIT.md` |
| `/market funnel <url>` | Funnel map + GA4 spec → `FUNNEL-ANALYSIS.md` |

### Brand & Voice

| Command | Output |
|---|---|
| `/market brand <url>` | Voice dimensions + archetype → `BRAND-VOICE.md` |
| `/market persona <url or niche>` | ICP profiles with psychographics → `PERSONAS.md` |
| `/market competitors <url>` | 5-competitor positioning matrix → `COMPETITOR-ANALYSIS.md` |

### Content & Copy

| Command | Output |
|---|---|
| `/market copy <page-type>` | Page rewrite in detected brand voice |
| `/market emails <type>` | Email sequence (welcome/nurture/launch/cold/abandon/reengage) |
| `/market social <topic>` | Multi-platform post pack (X, LinkedIn, IG, TikTok, Threads, XHS) |
| `/market video <topic>` | Hook + script + CTA for short-form video |
| `/market whatsapp <goal>` | WhatsApp broadcast copy + drip sequence |
| `/market ads <product>` | Platform-native ad copy (Meta, Google, LinkedIn, TikTok, XHS) |

### Growth & Optimisation

| Command | Output |
|---|---|
| `/market pricing <url>` | Pricing page teardown + restructure |
| `/market retention <url>` | Churn drivers + lifecycle plan → `RETENTION-PLAN.md` |
| `/market ab-test <element>` | A/B test hypotheses ranked by ICE score |

### Delivery

| Command | Output |
|---|---|
| `/market launch <product>` | 4-week launch plan → `LAUNCH-PLAN.md` |
| `/market proposal <client>` | Client proposal + SOW → `PROPOSAL.md` |
| `/market report [--format pdf\|html\|md]` | Compiled client-ready report |

---

## 8-Dimension Scoring System

Every audit produces a composite 0–100 score:

| Dimension | Weight | Agent |
|---|---|---|
| Content & Messaging | 20% | `market-content` |
| Conversion Optimisation | 18% | `market-conversion` |
| SEO & Discoverability | 15% | `market-technical` |
| AI Search (GEO) | 12% | `market-geo` |
| Competitive Positioning | 12% | `market-competitive` |
| Brand & Trust | 8% | `market-brand-agent` |
| Growth & Acquisition | 8% | `market-growth` |
| Localisation & Market Fit | 7% | `market-localisation` |

**Grade:** 90–100 A+ · 85–89 A · 80–84 B+ · 75–79 B · 70–74 C+ · 60–69 C · 50–59 D · <50 F

---

## Python Scripts

| Script | Purpose |
|---|---|
| `analyze_page.py <url>` | HTML, SEO, schema, tracking extraction |
| `competitor_scanner.py <url> [--count N]` | Multi-URL positioning scan |
| `geo_checker.py <url>` | AI search readiness scoring |
| `persona_builder.py <niche> [--market MY\|SG\|US]` | ICP persona profiles |
| `social_calendar.py <niche> [--days N]` | Content pillar + calendar |
| `content_calendar.py <brand> [--lang zh\|en\|my]` | 30-day multi-channel calendar |
| `ab_test_generator.py <element> <current>` | A/B hypotheses + ICE ranking |
| `hook_library.py <topic> [--format short\|long]` | Hook templates by vertical |
| `generate_html_report.py` | Self-contained HTML report (no dependencies) |
| `generate_pdf_report.py` | PDF report (requires reportlab) |

---

## Memory & Cross-Skill Integration

ProMarket v2 builds a knowledge graph across sessions. Each audit artifact is shared:

```
MARKETING-AUDIT.md  →  used by all skills as baseline
BRAND-VOICE.md      →  copy, emails, social, video, whatsapp, ads
PERSONAS.md         →  emails, social, video, whatsapp, ads, retention
COMPETITOR-ANALYSIS.md → audit, seo, pricing
SEO-AUDIT.md        →  audit, landing, copy
LANDING-CRO.md      →  audit, funnel, ab-test
FUNNEL-ANALYSIS.md  →  retention, launch, emails
GEO-AUDIT.md        →  seo, copy, report
```

Run `/market brand` once → all content generation skills automatically use the right voice.

---

## Business Type Detection

ProMarket v2 auto-detects and adapts to:

- **SaaS / B2B software** — trial friction, demo CTAs, enterprise trust
- **E-commerce** — PDP schema, cart UX, shipping clarity
- **Agency / Services** — case studies, booking flow, proposals
- **Local business** — NAP, GBP, local schema, reviews
- **Healthcare / Clinic** — trust signals, booking friction, compliance
- **Creator / Personal brand** — email capture, community, monetisation
- **Marketplace** — supply/demand copy, review systems
- **D2C / Consumer brand** — lifestyle imagery, loyalty, subscription

---

## Multi-Language Support

Detect language from user message. Content generation supports:

| Language | Code | Markets |
|---|---|---|
| English | `en` | MY, SG, AU, US, UK |
| 中文 Simplified | `zh` | CN, MY (Chinese), SG |
| Bahasa Malaysia | `my` | MY |
| Bahasa Indonesia | `id` | ID |
| Thai | `th` | TH |
| Vietnamese | `vi` | VN |

---

## Quick Snapshot Mode

Add `quick`, `snapshot`, `fast`, or `tldr` to any command for a 5-bullet summary:

```
/market audit https://example.com quick
```

---

## File Structure

```
promarket-v2/
├── install.sh                    # One-command installer
├── README.md
├── market/
│   └── SKILL.md                  # Root orchestrator (21 commands)
├── skills/
│   ├── market-audit/SKILL.md     # Full 8-dimension audit
│   ├── market-landing/SKILL.md   # CRO analysis
│   ├── market-seo/SKILL.md       # SEO + GEO
│   ├── market-local/SKILL.md     # Local SEO
│   ├── market-ai-search/SKILL.md # GEO readiness
│   ├── market-funnel/SKILL.md    # Funnel mapping
│   ├── market-brand/SKILL.md     # Brand voice
│   ├── market-persona/SKILL.md   # ICP personas
│   ├── market-competitors/SKILL.md
│   ├── market-copy/SKILL.md
│   ├── market-emails/SKILL.md
│   ├── market-social/SKILL.md
│   ├── market-video/SKILL.md
│   ├── market-whatsapp/SKILL.md  # NEW — WhatsApp marketing
│   ├── market-ads/SKILL.md
│   ├── market-pricing/SKILL.md   # NEW — Pricing teardown
│   ├── market-retention/SKILL.md # NEW — Lifecycle marketing
│   ├── market-ab-test/SKILL.md   # NEW — A/B test generator
│   ├── market-launch/SKILL.md
│   ├── market-proposal/SKILL.md
│   └── market-report/SKILL.md
├── agents/
│   ├── market-content.md         # Content & Messaging (20%)
│   ├── market-conversion.md      # Conversion Optimisation (18%)
│   ├── market-technical.md       # SEO & Discoverability (15%)
│   ├── market-geo.md             # AI Search / GEO (12%) ← NEW
│   ├── market-competitive.md     # Competitive Positioning (12%)
│   ├── market-brand-agent.md     # Brand & Trust (8%)
│   ├── market-growth.md          # Growth & Acquisition (8%)
│   └── market-localisation.md    # Localisation & Market Fit (7%) ← NEW
└── scripts/
    ├── analyze_page.py
    ├── competitor_scanner.py
    ├── geo_checker.py            # NEW
    ├── persona_builder.py
    ├── social_calendar.py
    ├── content_calendar.py
    ├── ab_test_generator.py
    ├── hook_library.py
    ├── generate_html_report.py
    └── generate_pdf_report.py
```

---

## vs. ai-marketing-claude (v1)

| Feature | v1 | v2 |
|---|---|---|
| Commands | 13 | 21 |
| Audit dimensions | 6 | **8** |
| Parallel agents | 5 | **8** |
| GEO / AI Search | ❌ | ✅ |
| Localisation dimension | ❌ | ✅ |
| WhatsApp marketing | ❌ | ✅ |
| Video scripts | ❌ | ✅ |
| Pricing teardown | ❌ | ✅ |
| Retention / lifecycle | ❌ | ✅ |
| A/B test generator | ❌ | ✅ |
| Multi-language content | ❌ | ✅ EN/ZH/MY/ID/TH/VI |
| Local SEO command | ❌ | ✅ |
| HTML + PDF reports | ❌ | ✅ |
| ICE scoring for tests | ❌ | ✅ |

---

## License

MIT — free to use, fork, and extend.

Built with ❤️ for marketing consultants, agency owners, and growth hackers.
