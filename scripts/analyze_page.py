#!/usr/bin/env python3
"""
analyze_page.py — HTML, SEO, schema, tracking extraction
Usage: python3 scripts/analyze_page.py <url>
"""

import sys
import json
import re
import urllib.request
import urllib.parse
from html.parser import HTMLParser


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta = {}
        self.headings = {"h1": [], "h2": [], "h3": []}
        self.links = []
        self.images = []
        self.schema_blocks = []
        self.text_content = []
        self._current_tag = None
        self._in_script = False
        self._in_style = False
        self._script_type = None

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        self._current_tag = tag

        if tag == "title":
            self._in_script = False
        elif tag == "script":
            self._in_script = True
            self._script_type = attrs_dict.get("type", "")
        elif tag == "style":
            self._in_style = True
        elif tag == "meta":
            name = attrs_dict.get("name", attrs_dict.get("property", ""))
            content = attrs_dict.get("content", "")
            if name and content:
                self.meta[name] = content
        elif tag == "a":
            href = attrs_dict.get("href", "")
            text = attrs_dict.get("title", "")
            if href:
                self.links.append({"href": href, "text": text})
        elif tag == "img":
            self.images.append({
                "src": attrs_dict.get("src", ""),
                "alt": attrs_dict.get("alt", ""),
                "has_alt": "alt" in attrs_dict
            })

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_script = False
            self._script_type = None
        elif tag == "style":
            self._in_style = False

    def handle_data(self, data):
        if self._in_style:
            return
        if self._in_script:
            if self._script_type and "json" in self._script_type:
                data_stripped = data.strip()
                if "@context" in data_stripped:
                    self.schema_blocks.append(data_stripped)
            return
        if self._current_tag == "title":
            self.title = data.strip()
        elif self._current_tag in ("h1", "h2", "h3"):
            text = data.strip()
            if text:
                self.headings[self._current_tag].append(text)
        text = data.strip()
        if text and len(text) > 3:
            self.text_content.append(text)


def fetch_url(url):
    if not url.startswith("http"):
        url = "https://" + url
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (ProMarket-v2 Audit Bot; compatible)"}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode("utf-8", errors="replace"), resp.geturl()
    except Exception as e:
        return None, str(e)


def analyze(url):
    print(f"\n🔍 Analyzing: {url}\n{'='*60}")
    html, final_url = fetch_url(url)
    if not html:
        print(f"❌ Could not fetch page: {final_url}")
        sys.exit(1)

    parser = PageParser()
    parser.feed(html)

    # SEO checks
    title_len = len(parser.title)
    meta_desc = parser.meta.get("description", "")
    meta_desc_len = len(meta_desc)
    canonical = "canonical" in html.lower()
    has_og = "og:title" in parser.meta
    has_twitter = "twitter:title" in parser.meta
    has_https = final_url.startswith("https://")

    # Schema detection
    schema_types = []
    for block in parser.schema_blocks:
        try:
            data = json.loads(block)
            if isinstance(data, dict):
                schema_types.append(data.get("@type", "Unknown"))
            elif isinstance(data, list):
                schema_types.extend([d.get("@type", "") for d in data if isinstance(d, dict)])
        except Exception:
            pass

    # Image audit
    images_missing_alt = [img for img in parser.images if not img["has_alt"] or not img["alt"]]

    # Word count
    word_count = sum(len(t.split()) for t in parser.text_content)

    # Tracking detection
    has_ga4 = "gtag" in html or "GA_MEASUREMENT_ID" in html or "G-" in html
    has_fbpixel = "fbq(" in html or "facebook.net/en_US/fbevents" in html
    has_gtm = "googletagmanager.com/gtm.js" in html

    # Output report
    print(f"📄 TITLE: {parser.title!r} ({title_len} chars)")
    print(f"   {'✅' if 10 <= title_len <= 60 else '⚠️ '} Target: 10–60 chars")

    print(f"\n📝 META DESCRIPTION: {meta_desc!r[:100]} ({meta_desc_len} chars)")
    print(f"   {'✅' if 120 <= meta_desc_len <= 160 else '⚠️ '} Target: 120–160 chars")

    print(f"\n🔤 HEADINGS:")
    for level, items in parser.headings.items():
        print(f"   {level.upper()} ({len(items)}): {items[:3]}")

    print(f"\n🔗 LINKS: {len(parser.links)} total")
    internal = [l for l in parser.links if not l["href"].startswith("http")]
    print(f"   Internal: {len(internal)} | External: {len(parser.links) - len(internal)}")

    print(f"\n🖼️  IMAGES: {len(parser.images)} total | Missing alt: {len(images_missing_alt)}")
    print(f"   {'✅' if not images_missing_alt else '⚠️ '} Alt text coverage")

    print(f"\n📊 SCHEMA MARKUP: {schema_types if schema_types else 'None detected'}")

    print(f"\n📡 TRACKING:")
    print(f"   GA4: {'✅' if has_ga4 else '❌'} | GTM: {'✅' if has_gtm else '❌'} | FB Pixel: {'✅' if has_fbpixel else '❌'}")

    print(f"\n⚙️  TECHNICAL:")
    print(f"   HTTPS: {'✅' if has_https else '❌'} | Canonical: {'✅' if canonical else '❌'}")
    print(f"   OG Tags: {'✅' if has_og else '❌'} | Twitter Cards: {'✅' if has_twitter else '❌'}")

    print(f"\n📖 CONTENT: ~{word_count} words")

    print(f"\n{'='*60}")
    return {
        "url": final_url,
        "title": parser.title,
        "title_length": title_len,
        "meta_description": meta_desc,
        "meta_description_length": meta_desc_len,
        "h1": parser.headings["h1"],
        "h2": parser.headings["h2"],
        "schema_types": schema_types,
        "image_count": len(parser.images),
        "images_missing_alt": len(images_missing_alt),
        "word_count": word_count,
        "has_https": has_https,
        "has_canonical": canonical,
        "has_ga4": has_ga4,
        "has_gtm": has_gtm,
        "has_fbpixel": has_fbpixel,
        "has_og_tags": has_og,
        "link_count": len(parser.links),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/analyze_page.py <url>")
        sys.exit(1)
    result = analyze(sys.argv[1])
    output_file = "page_analysis.json"
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\n💾 Raw data saved to {output_file}")
