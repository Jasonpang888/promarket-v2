#!/usr/bin/env python3
"""
social_calendar.py — Content pillar + 30-day calendar generator
Usage: python3 scripts/social_calendar.py <niche> [--days N]
"""

import sys
import json
from datetime import datetime, timedelta

CONTENT_PILLARS = {
    "clinic": [
        ("Educational", "Health tip", "Share one actionable health tip relevant to your clinic's specialty"),
        ("Social Proof", "Patient story", "Share a (consented) patient success story or transformation"),
        ("Behind the Scenes", "Team/clinic life", "Show your team, equipment, or a day at the clinic"),
        ("Promotional", "Service highlight", "Highlight one service with benefits and booking CTA"),
        ("Community", "Q&A / Poll", "Ask a health question or run a poll to drive engagement"),
    ],
    "saas": [
        ("Educational", "How-to / Tutorial", "Teach one skill related to your product's use case"),
        ("Social Proof", "Case study snippet", "Share a customer result with specific metrics"),
        ("Product", "Feature spotlight", "Show one feature in action with a use case"),
        ("Thought leadership", "Industry insight", "Share an opinion or data point about your industry"),
        ("Community", "Question / Discussion", "Ask your audience about their biggest challenge"),
    ],
    "ecommerce": [
        ("Product", "Product showcase", "Feature a product with lifestyle imagery and benefits"),
        ("Social Proof", "Customer review", "Share a real customer review or unboxing photo"),
        ("Educational", "How to use / Style tip", "Teach customers how to get the most from your product"),
        ("Promotional", "Sale / Offer", "Announce a deal, bundle, or limited-time offer"),
        ("Community", "Poll / UGC", "Ask for opinions or reshare customer content"),
    ],
    "default": [
        ("Educational", "Tips & Insights", "Share expert knowledge valuable to your audience"),
        ("Social Proof", "Testimonial/Case Study", "Showcase a customer result or success story"),
        ("Brand Story", "Behind the Scenes", "Show your process, team, or values in action"),
        ("Promotional", "Offer/Service", "Present a product, service, or limited offer"),
        ("Engagement", "Question/Poll", "Ask your audience something to spark conversation"),
    ],
}

PLATFORMS = ["Instagram", "Facebook", "LinkedIn", "TikTok", "WhatsApp Status", "XHS"]

POST_FORMATS = {
    "Instagram": ["Carousel (edu)", "Single image", "Reel (15s)", "Story poll", "Carousel (social proof)"],
    "Facebook": ["Long-form post", "Image post", "Video", "Poll", "Share/reshare"],
    "LinkedIn": ["Personal story", "Data post", "How-to list", "Industry take", "Team post"],
    "TikTok": ["Tutorial video", "Before/after", "Story time", "Trend audio", "POV video"],
    "WhatsApp Status": ["Image + caption", "Short tip", "Promotion", "Poll (WAB API)", "Video clip"],
    "XHS": ["图文 (image + text)", "故事分享", "测评", "攻略", "问答"],
}

POSTING_TIMES = {
    "Instagram": "11am–1pm or 7–9pm (UTC+8)",
    "Facebook": "9am–11am or 7–9pm (UTC+8)",
    "LinkedIn": "Tue–Thu 9–11am (UTC+8)",
    "TikTok": "7–9pm or 10pm–midnight (UTC+8)",
    "WhatsApp Status": "7–9am or 8–10pm (UTC+8)",
    "XHS": "12–2pm or 8–10pm (UTC+8)",
}


def generate_calendar(niche, days=30):
    pillars = CONTENT_PILLARS.get(niche.lower(), CONTENT_PILLARS["default"])
    start_date = datetime.today()

    print(f"\n📅 30-Day Content Calendar — Niche: {niche}")
    print(f"{'='*70}\n")

    calendar = []
    # 5-day rotation through pillars, skip weekends for LinkedIn
    for day_offset in range(days):
        date = start_date + timedelta(days=day_offset)
        day_name = date.strftime("%a")
        date_str = date.strftime("%Y-%m-%d")
        pillar_idx = day_offset % len(pillars)
        pillar_type, pillar_name, pillar_desc = pillars[pillar_idx]

        # Platform selection by day of week
        if day_name in ("Mon", "Wed", "Fri"):
            platform = "Instagram"
        elif day_name in ("Tue", "Thu"):
            platform = "LinkedIn" if niche.lower() == "saas" else "Facebook"
        elif day_name == "Sat":
            platform = "TikTok"
        else:  # Sun
            platform = "XHS"

        formats = POST_FORMATS.get(platform, ["Post"])
        post_format = formats[day_offset % len(formats)]

        entry = {
            "date": date_str,
            "day": day_name,
            "platform": platform,
            "pillar": pillar_type,
            "content_theme": pillar_name,
            "description": pillar_desc,
            "format": post_format,
            "best_time": POSTING_TIMES.get(platform, "9am–11am"),
        }
        calendar.append(entry)

        print(f"{date_str} ({day_name}) | {platform:<15} | {pillar_type:<15} | {pillar_name}")
        print(f"   📌 {pillar_desc[:70]}")
        print(f"   Format: {post_format} | Post at: {entry['best_time'][:20]}\n")

    # Pillar breakdown summary
    print(f"{'='*70}")
    print("📊 CONTENT MIX SUMMARY")
    from collections import Counter
    pillar_counts = Counter(e["pillar"] for e in calendar)
    for pillar, count in pillar_counts.items():
        pct = count / len(calendar) * 100
        bar = "█" * int(pct / 5)
        print(f"  {pillar:<20} {count:>2} posts  {pct:.0f}%  {bar}")

    print(f"\n🕐 OPTIMAL POSTING TIMES")
    for platform, time in POSTING_TIMES.items():
        print(f"  {platform:<20} {time}")

    output = {"niche": niche, "days": days, "calendar": calendar}
    with open("content_calendar.json", "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"\n💾 Calendar saved to content_calendar.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/social_calendar.py <niche> [--days N]")
        sys.exit(1)
    niche = sys.argv[1]
    days = 30
    if "--days" in sys.argv:
        idx = sys.argv.index("--days")
        days = int(sys.argv[idx + 1])
    generate_calendar(niche, days)
