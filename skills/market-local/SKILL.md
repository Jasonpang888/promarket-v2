---
name: market-local
description: >
  Local SEO audit including Google Business Profile, NAP consistency, reviews, and local schema.
  Invoked by `/market local <url or business name>`. Produces LOCAL-SEO.md.
---

# `/market local` — Local SEO Audit

## What This Skill Does

Audits local SEO health: Google Business Profile (GBP), NAP (Name/Address/Phone) consistency,
local schema, citations, reviews, and "near me" keyword positioning.
Output: `LOCAL-SEO.md`

---

## Execution Protocol

### Step 1 — Gather Data

```bash
python3 scripts/analyze_page.py <url>
```

If only a business name is given (no URL), search for the website first.

### Step 2 — Google Business Profile Audit

Score each element 0–5:
- [ ] GBP claimed and verified?
- [ ] Business name matches website exactly?
- [ ] Primary category correct?
- [ ] Secondary categories (up to 9) set?
- [ ] Address complete and formatted correctly?
- [ ] Phone number with local area code?
- [ ] Business hours complete (including special hours)?
- [ ] Website URL linked?
- [ ] Products/Services listed with descriptions?
- [ ] Photos: exterior, interior, team, products (min 10 photos)?
- [ ] Posts published in last 7 days?
- [ ] Q&A section populated?
- [ ] Messaging enabled?
- [ ] Booking link integrated?

### Step 3 — NAP Consistency Check

Check NAP (Name, Address, Phone) consistency across:
- Website header/footer
- GBP listing
- Facebook Business Page
- Yelp / TripAdvisor / industry directories
- Schema markup on website

Flag any discrepancies. Even minor differences (St vs Street, +60 vs 0) harm local rankings.

### Step 4 — Local Schema Audit

Check for LocalBusiness schema (or subtype: MedicalClinic, Restaurant, etc.):
Required fields: name, address, telephone, openingHours, geo, url, image, priceRange.
Validate JSON-LD is error-free and complete.

### Step 5 — Review Analysis

| Platform | Count | Avg Rating | Response Rate | Latest Review |
|---|---|---|---|---|
| Google | | | | |
| Facebook | | | | |
| [Industry-specific] | | | | |

Review response best practices:
- Respond to ALL reviews within 48h
- Thank positive reviewers by name
- Address negative reviews: acknowledge, apologise, offer offline resolution

### Step 6 — Local Keyword Opportunities

Identify top 10 "near me" and geo-modified keywords for the business type and location.
| Keyword | Monthly Searches (est.) | Rank | Action |

### Step 7 — Citation Building

List top 10 missing citation opportunities for the market (MY/SG/AU/US/UK):
| Directory | Priority | Free/Paid | Status |

### Step 8 — Output LOCAL-SEO.md

```markdown
# Local SEO Audit — [Business Name]
**Date:** [YYYY-MM-DD]  **Location:** [City, Country]

## Local SEO Score: [XX/100]

## GBP Audit [XX/50]
## NAP Consistency [XX/20]
## Local Schema [XX/15]
## Review Profile [XX/10]
## Local Keywords [XX/5]

## Critical Fixes (this week)
## 30-Day Local SEO Plan
## Citation Building Checklist
## Review Response Templates
```
