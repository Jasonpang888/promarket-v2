---
name: market-seo
description: >
  On-page, technical, and GEO SEO audit.
  Invoked by `/market seo <url>`. Produces SEO-AUDIT.md.
---

# `/market seo` — SEO & GEO Audit

## What This Skill Does

Full SEO audit covering on-page signals, technical health, schema markup, and Generative Engine Optimisation (GEO) readiness.
Output: `SEO-AUDIT.md`

---

## Execution Protocol

### Step 1 — Crawl & Extract

```bash
python3 scripts/analyze_page.py <url>
python3 scripts/geo_checker.py <url>
```

Load `COMPETITOR-ANALYSIS.md` if present for keyword gap context.

### Step 2 — On-Page Analysis

| Element | Check | Score |
|---|---|---|
| Title tag | ≤60 chars, contains primary keyword | /10 |
| Meta description | 120–160 chars, CTA included | /10 |
| H1 | One H1, matches search intent | /10 |
| H2–H6 structure | Logical hierarchy, keyword-rich | /10 |
| Image alt text | Descriptive, not keyword-stuffed | /5 |
| Internal linking | 3+ contextual links, anchor text varied | /5 |
| URL structure | Short, descriptive, hyphens | /5 |
| Content depth | Word count vs. SERP average | /5 |

### Step 3 — Technical SEO

| Check | Pass/Fail | Notes |
|---|---|---|
| Core Web Vitals (LCP/FID/CLS) | | |
| Mobile-friendliness | | |
| HTTPS | | |
| Canonical tag | | |
| robots.txt / sitemap.xml | | |
| Hreflang (if multilingual) | | |
| Structured data (JSON-LD) | | |
| Page speed (mobile) | | |
| Duplicate content signals | | |
| 404 / redirect chains | | |

### Step 4 — Schema Markup Audit

Check for: Organization, LocalBusiness, Product, FAQPage, Review, BreadcrumbList, Article, HowTo.
For each: present? valid? complete? Score /5 per schema type expected for this business type.

### Step 5 — GEO Readiness (AI Search)

```bash
python3 scripts/geo_checker.py <url>
```

Score these signals:
- Answer-format content (direct answers to questions)
- Entity coverage (brand, people, location, product entities defined)
- Structured data completeness
- E-E-A-T signals (author bio, credentials, citations)
- FAQ sections with conversational Q&A
- "Featured snippet" formatted content

### Step 6 — Keyword Opportunities

List top 10 keyword opportunities:
| Keyword | Intent | Difficulty | Current Rank | Action |
|---|---|---|---|---|

### Step 7 — Output SEO-AUDIT.md

```markdown
# SEO Audit — [URL]
**Date:** [YYYY-MM-DD]

## Scores
| Category | Score |
|---|---|
| On-Page | XX/60 |
| Technical | XX/25 |
| GEO Readiness | XX/15 |
| **Total** | **XX/100** |

## Critical Issues
## On-Page Findings
## Technical Findings
## GEO / AI Search Findings
## Schema Recommendations
## Keyword Opportunities
## 30-Day SEO Action Plan
```
