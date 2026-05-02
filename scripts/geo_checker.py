#!/usr/bin/env python3
"""
geo_checker.py — AI search (GEO) readiness scoring
Usage: python3 scripts/geo_checker.py <url>
"""

import sys
import json
import re
import urllib.request


def fetch(url):
    if not url.startswith("http"):
        url = "https://" + url
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ProMarket-v2 GEO Checker)"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"❌ Fetch error: {e}")
        sys.exit(1)


def check_geo(url):
    print(f"\n🤖 GEO Readiness Check: {url}\n{'='*60}")
    html = fetch(url)
    html_lower = html.lower()

    results = {}

    # 1. Entity coverage
    has_org_schema = '"organization"' in html_lower
    has_person_schema = '"person"' in html_lower
    has_about_page = "/about" in html_lower or "about us" in html_lower or "about-us" in html_lower
    has_address = any(kw in html_lower for kw in ["address", "street", "jalan", "level ", "floor"])
    entity_score = sum([has_org_schema * 8, has_person_schema * 6, has_about_page * 6, has_address * 5])
    results["entity_coverage"] = {"score": min(entity_score, 25), "max": 25, "details": {
        "organization_schema": has_org_schema,
        "person_schema": has_person_schema,
        "about_page": has_about_page,
        "address_present": has_address,
    }}

    # 2. Answer-format content
    has_faq = "faq" in html_lower or "frequently asked" in html_lower
    has_faq_schema = '"faqpage"' in html_lower
    has_howto = "how to" in html_lower or "step 1" in html_lower or "how-to" in html_lower
    has_stats = bool(re.search(r'\d+%|\d+,\d+|\d+ (clients|customers|patients|users)', html_lower))
    has_definitions = "what is " in html_lower or "what are " in html_lower
    answer_score = sum([has_faq * 8, has_faq_schema * 5, has_howto * 6, has_stats * 4, has_definitions * 2])
    results["answer_format_content"] = {"score": min(answer_score, 25), "max": 25, "details": {
        "faq_section": has_faq,
        "faq_schema": has_faq_schema,
        "howto_content": has_howto,
        "statistics": has_stats,
        "definition_content": has_definitions,
    }}

    # 3. E-E-A-T signals
    has_author = "author" in html_lower or "written by" in html_lower
    has_credentials = any(kw in html_lower for kw in ["dr.", "phd", "certified", "licensed", "registered", "diploma"])
    has_citations = 'href="http' in html and ("source" in html_lower or "according to" in html_lower or "study" in html_lower)
    has_date = bool(re.search(r'20(2[0-9]|3[0-5])', html))
    eeat_score = sum([has_author * 6, has_credentials * 6, has_citations * 5, has_date * 3])
    results["eeat_signals"] = {"score": min(eeat_score, 20), "max": 20, "details": {
        "author_bylines": has_author,
        "credentials": has_credentials,
        "external_citations": has_citations,
        "content_dates": has_date,
    }}

    # 4. Structured data
    schema_types = re.findall(r'"@type"\s*:\s*"([^"]+)"', html)
    has_faqpage = "FAQPage" in schema_types
    has_howto_schema = "HowTo" in schema_types
    has_article = "Article" in schema_types or "BlogPosting" in schema_types
    has_sameas = '"sameas"' in html_lower
    has_speakable = '"speakable"' in html_lower
    schema_score = sum([has_faqpage * 5, has_howto_schema * 4, has_article * 3, has_sameas * 2, has_speakable * 1])
    results["structured_data"] = {"score": min(schema_score, 15), "max": 15, "details": {
        "faqpage_schema": has_faqpage,
        "howto_schema": has_howto_schema,
        "article_schema": has_article,
        "sameas_links": has_sameas,
        "speakable_schema": has_speakable,
        "all_types": list(set(schema_types)),
    }}

    # 5. Content freshness
    recent_year = bool(re.search(r'2025|2026', html))
    has_lastmod = "lastmod" in html_lower or "last updated" in html_lower or "last modified" in html_lower
    has_blog = "blog" in html_lower or "news" in html_lower or "article" in html_lower
    freshness_score = sum([recent_year * 5, has_lastmod * 3, has_blog * 2])
    results["content_freshness"] = {"score": min(freshness_score, 10), "max": 10, "details": {
        "recent_dates": recent_year,
        "last_modified": has_lastmod,
        "blog_news": has_blog,
    }}

    # 6. AI crawler access
    # We can't fetch robots.txt in this script easily, so flag as manual check
    has_ai_block = "gptbot" in html_lower or "claudebot" in html_lower
    tech_score = 3 if not has_ai_block else 0  # Assume allowed unless blocked
    results["technical_access"] = {"score": tech_score, "max": 5, "details": {
        "ai_crawlers_note": "Check robots.txt manually for GPTBot, ClaudeBot, PerplexityBot rules",
        "ai_bot_referenced_in_html": has_ai_block,
    }}

    # Total
    total = sum(v["score"] for v in results.values())
    max_total = sum(v["max"] for v in results.values())

    print(f"\n{'Category':<30} {'Score':>6} {'Max':>4}")
    print("-" * 42)
    labels = {
        "entity_coverage": "Entity Coverage",
        "answer_format_content": "Answer-Format Content",
        "eeat_signals": "E-E-A-T Signals",
        "structured_data": "Structured Data",
        "content_freshness": "Content Freshness",
        "technical_access": "Technical Access",
    }
    for key, val in results.items():
        bar = "█" * val["score"] + "░" * (val["max"] - val["score"])
        print(f"{labels.get(key, key):<30} {val['score']:>3}/{val['max']:<3}  {bar}")

    grade = "A+" if total >= 90 else "A" if total >= 85 else "B+" if total >= 80 else "B" if total >= 75 else "C+" if total >= 70 else "C" if total >= 60 else "D" if total >= 50 else "F"
    print(f"\n{'='*42}")
    print(f"GEO READINESS SCORE: {total}/{max_total} — Grade {grade}")
    print(f"{'='*42}")

    output = {"url": url, "total_score": total, "max_score": max_total, "grade": grade, "dimensions": results}
    with open("geo_audit.json", "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n💾 Saved to geo_audit.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/geo_checker.py <url>")
        sys.exit(1)
    check_geo(sys.argv[1])
