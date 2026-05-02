#!/usr/bin/env python3
"""
competitor_scanner.py — Multi-URL competitor positioning scan
Usage: python3 scripts/competitor_scanner.py <url> [--count N]
"""

import sys
import json
import urllib.request
from html.parser import HTMLParser


class TitleMetaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta_desc = ""
        self.h1 = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            attrs_dict = dict(attrs)
            name = attrs_dict.get("name", attrs_dict.get("property", ""))
            if name in ("description", "og:description"):
                self.meta_desc = self.meta_desc or attrs_dict.get("content", "")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()


def fetch_minimal(url):
    if not url.startswith("http"):
        url = "https://" + url
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (ProMarket-v2 Competitor Scanner)"}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read(50000).decode("utf-8", errors="replace")
            return html, True
    except Exception as e:
        return str(e), False


def scan_competitor(url):
    print(f"\n  Scanning: {url}")
    html, success = fetch_minimal(url)
    if not success:
        return {"url": url, "error": html}

    parser = TitleMetaParser()
    parser.feed(html)

    has_pricing = "/pricing" in html.lower() or "pricing" in html.lower()
    has_free_trial = "free trial" in html.lower() or "try for free" in html.lower() or "start free" in html.lower()
    has_testimonials = "testimonial" in html.lower() or "review" in html.lower() or "★" in html
    schema_types = []
    if '"@type"' in html:
        import re
        schema_types = re.findall(r'"@type"\s*:\s*"([^"]+)"', html)

    result = {
        "url": url,
        "title": parser.title[:100],
        "meta_description": parser.meta_desc[:200],
        "has_pricing_page": has_pricing,
        "has_free_trial": has_free_trial,
        "has_testimonials": has_testimonials,
        "schema_types": list(set(schema_types)),
    }

    print(f"    Title: {result['title'][:60]!r}")
    print(f"    Meta: {result['meta_description'][:60]!r}")
    print(f"    Pricing: {'✅' if has_pricing else '❌'} | Trial: {'✅' if has_free_trial else '❌'} | Testimonials: {'✅' if has_testimonials else '❌'}")
    return result


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/competitor_scanner.py <url> [--count N]")
        print("       python3 scripts/competitor_scanner.py url1,url2,url3")
        sys.exit(1)

    target = sys.argv[1]
    count = 5
    if "--count" in sys.argv:
        idx = sys.argv.index("--count")
        count = int(sys.argv[idx + 1])

    # Accept comma-separated list or single URL
    urls = [u.strip() for u in target.split(",") if u.strip()]
    if len(urls) == 1:
        print(f"\n⚡ Competitor Scanner — Target: {target}")
        print(f"   Provide competitor URLs as comma-separated list, or add them when prompted.")
        print(f"   Example: python3 scripts/competitor_scanner.py comp1.com,comp2.com,comp3.com")
        urls = [target]

    print(f"\n🏁 Scanning {len(urls)} competitor(s)...\n{'='*60}")
    results = []
    for url in urls[:count]:
        result = scan_competitor(url)
        results.append(result)

    # Comparison table
    print(f"\n{'='*60}")
    print("📊 COMPETITOR COMPARISON MATRIX")
    print(f"{'='*60}")
    print(f"{'URL':<35} {'Title':<40} {'Trial':^5} {'Pricing':^7} {'Proof':^5}")
    print("-" * 100)
    for r in results:
        if "error" not in r:
            print(f"{r['url'][:34]:<35} {r['title'][:39]:<40} {'✅' if r['has_free_trial'] else '❌':^5} {'✅' if r['has_pricing_page'] else '❌':^7} {'✅' if r['has_testimonials'] else '❌':^5}")

    output_file = "competitor_scan.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n💾 Raw data saved to {output_file}")


if __name__ == "__main__":
    main()
