---
name: market-ai-search
description: >
  Generative Engine Optimisation (GEO) audit — readiness for ChatGPT, Perplexity, Google AI Overviews.
  Invoked by `/market ai-search <url>`. Produces GEO-AUDIT.md.
---

# `/market ai-search` — GEO / AI Search Readiness Audit

## What This Skill Does

Assesses how well a website is positioned to appear in AI-generated answers from
ChatGPT, Perplexity AI, Google AI Overviews, Bing Copilot, and similar systems.
Output: `GEO-AUDIT.md`

---

## Background: Why GEO Matters

Traditional SEO ranks pages. GEO makes content *cited* by AI systems.
AI models favour content that is:
- Authoritative (E-E-A-T signals)
- Structured (FAQ, How-To, definitions)
- Entity-rich (named entities clearly defined)
- Direct (answers questions in the first paragraph)
- Fresh (recently updated, with dates)

---

## Execution Protocol

### Step 1 — Crawl

```bash
python3 scripts/analyze_page.py <url>
python3 scripts/geo_checker.py <url>
```

### Step 2 — GEO Scoring Rubric (100 pts)

**Entity Coverage (25 pts)**
- [ ] Brand entity clearly defined on homepage (name, location, founding, industry)
- [ ] Key people entities: founder/team named with credentials
- [ ] Product/service entities: each offering named and described
- [ ] Location entities: address, service area, maps embed
- [ ] Wikidata / Wikipedia mentions (if applicable)

**Answer-Format Content (25 pts)**
- [ ] FAQ section present with conversational Q&A?
- [ ] How-To guides / step-by-step content?
- [ ] Definition blocks ("What is X?" answered directly)?
- [ ] Comparison content ("X vs Y")?
- [ ] Statistical claims with cited sources?

**E-E-A-T Signals (20 pts)**
- [ ] Author bylines with credentials?
- [ ] About page with team bios and experience?
- [ ] Third-party citations / media mentions?
- [ ] Peer reviews / certifications displayed?
- [ ] Content dates visible and recent?

**Structured Data (15 pts)**
- [ ] FAQPage schema
- [ ] HowTo schema
- [ ] Article / BlogPosting with datePublished
- [ ] Organization with sameAs links to social/Wikipedia
- [ ] Speakable schema (for voice AI)

**Content Freshness (10 pts)**
- [ ] Last modified dates shown?
- [ ] News / blog updated within 30 days?
- [ ] Sitemap includes lastmod?

**Technical Access (5 pts)**
- [ ] robots.txt allows AI crawlers (GPTBot, ClaudeBot, PerplexityBot)?
- [ ] No AI-blocking in user-agent rules?

### Step 3 — AI Visibility Test

Simulate likely queries an AI would answer about this business type:
1. "What is the best [service] in [location]?"
2. "How does [service] work?"
3. "Is [business name] reputable?"

For each: what content on the site would support an AI citing this business?
What is missing?

### Step 4 — Output GEO-AUDIT.md

```markdown
# GEO / AI Search Audit — [URL]
**Date:** [YYYY-MM-DD]  **GEO Score:** [XX/100]

## Score Breakdown
| Category | Score | Max |
|---|---|---|
| Entity Coverage | | 25 |
| Answer-Format Content | | 25 |
| E-E-A-T Signals | | 20 |
| Structured Data | | 15 |
| Content Freshness | | 10 |
| Technical Access | | 5 |

## AI Visibility Gaps
## Quick Wins (< 1 hour each)
## Content Roadmap for GEO
## Schema Implementation Guide
## robots.txt Recommendations
```
