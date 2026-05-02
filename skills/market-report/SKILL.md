---
name: market-report
description: >
  Compiles all audit artifacts into a client-ready report (PDF, HTML, or MD).
  Invoked by `/market report [--format pdf|html|md]`.
---

# `/market report` — Report Compiler

## What This Skill Does

Reads all artifacts in the project root and compiles them into a single
polished client-ready report in the requested format.
Formats: PDF (`--format pdf`), HTML (`--format html`, default), Markdown (`--format md`).

---

## Execution Protocol

### Step 1 — Scan Available Artifacts

Check project root for all `.md` files:
```bash
ls -la *.md 2>/dev/null
```

Available artifacts to include (in order):
1. `MARKETING-AUDIT.md` — composite scores + top findings
2. `SEO-AUDIT.md` — SEO findings
3. `GEO-AUDIT.md` — AI search readiness
4. `LANDING-CRO.md` — conversion analysis
5. `BRAND-VOICE.md` — voice guide
6. `PERSONAS.md` — ICP profiles
7. `COMPETITOR-ANALYSIS.md` — competitive map
8. `FUNNEL-ANALYSIS.md` — funnel map
9. `LOCAL-SEO.md` — local SEO
10. `RETENTION-PLAN.md` — lifecycle plan
11. `LAUNCH-PLAN.md` — launch calendar

### Step 2 — Report Structure

```
COVER PAGE
  Logo placeholder | Client name | Report title | Date | Prepared by

EXECUTIVE SUMMARY (1 page)
  Composite score | Grade | Top 3 findings | Top 3 recommendations

SCORE DASHBOARD (1 page)
  8-dimension score table + visual bar chart (ASCII or HTML)

DETAILED FINDINGS (one section per artifact)
  Key findings only — link to full artifact for detail

TOP 10 REVENUE OPPORTUNITIES (1 page)
  Ranked by revenue_impact, with effort rating

30-DAY ACTION PLAN (1 page)
  Week-by-week priority list

APPENDIX
  Full artifact content
```

### Step 3 — Format-Specific Generation

#### HTML Report
```bash
python3 scripts/generate_html_report.py
```
Produces `MARKETING-REPORT.html` — self-contained, no external dependencies.
Includes: navigation sidebar, score gauges, collapsible sections, print stylesheet.

#### PDF Report
```bash
python3 scripts/generate_pdf_report.py
```
Produces `MARKETING-REPORT.pdf` — requires reportlab.
Includes: cover page, headers/footers, page numbers, table of contents.

#### Markdown Report
Compile all artifacts into a single `MARKETING-REPORT.md` with:
- Table of contents with anchor links
- Score summary table at top
- Each artifact as a section

### Step 4 — Report Delivery

After generating:
1. State the output file path
2. Summarise: composite score, grade, top 3 priority actions
3. Suggest: "Next step — run `/market proposal <client>` to turn this into a paid engagement."

### Step 5 — White-Label Option

If the user says "white label" or "client version":
- Remove ProMarket v2 branding
- Replace "ProMarket" references with agency name
- Add agency logo placeholder
- Soften score presentation (show opportunities, not failures)
