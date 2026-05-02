#!/usr/bin/env python3
"""
content_calendar.py — 30-day multi-channel content calendar with copy
Usage: python3 scripts/content_calendar.py <brand> [--lang zh|en|my]
"""

import sys
import json
from datetime import datetime, timedelta

CHANNEL_SCHEDULE = {
    "Mon": [("Instagram", "Carousel / Educational"), ("WhatsApp Status", "Quick tip")],
    "Tue": [("LinkedIn", "Thought leadership"), ("Email", "Newsletter / nurture")],
    "Wed": [("TikTok", "Short video"), ("Instagram Stories", "Poll or Q&A")],
    "Thu": [("Facebook", "Community post"), ("XHS", "图文 content")],
    "Fri": [("Instagram", "Social proof / testimonial"), ("WhatsApp Broadcast", "Weekly roundup")],
    "Sat": [("TikTok", "Behind-the-scenes or fun"), ("Instagram Reels", "Product showcase")],
    "Sun": [("Email", "Reflection / inspiration"), ("Instagram", "Lifestyle / brand values")],
}

COPY_STARTERS = {
    "en": {
        "educational": ["Here's something most people don't know about", "Quick tip that saved our clients hours:", "The #1 mistake in", "If you're struggling with"],
        "social_proof": ["Meet [Client Name], who came to us with", "From [X] to [Y] — here's how", "Real results from a real client:", "This is what success looks like:"],
        "promo": ["This week only:", "Limited spots available for", "We're opening up", "Now accepting new clients for"],
        "engagement": ["Question for you:", "We want to know:", "Drop a 🙋 if you've ever", "Hot take:"],
    },
    "zh": {
        "educational": ["你知道吗？", "一个很多人不知道的技巧：", "最常见的错误是", "如果你在为…烦恼"],
        "social_proof": ["来看看我们的客户成果 👇", "从…到…，这是他们的故事", "真实案例分享：", "成功案例来了！"],
        "promo": ["本周特别优惠：", "名额有限，立即预约", "现在开放报名", "限时活动"],
        "engagement": ["你觉得呢？", "来告诉我们：", "评论区留下你的想法 💬", "你有没有遇到过…"],
    },
    "my": {
        "educational": ["Tau tak?", "Tips yang ramai tak tahu:", "Kesilapan paling biasa dalam", "Kalau korang tengah struggle dengan"],
        "social_proof": ["Tengok hasil client kami 👇", "Dari…ke…, ini kisah mereka", "Real result dari client sebenar:", "Inilah kejayaan!"],
        "promo": ["Minggu ni je:", "Tempat terhad, daftar sekarang", "Kami buka slot baru untuk", "Promosi terhad"],
        "engagement": ["Pendapat korang?", "Kami nak tahu:", "Komen kalau korang pernah", "Hot take:"],
    },
}


def generate_calendar(brand, lang="en"):
    starters = COPY_STARTERS.get(lang, COPY_STARTERS["en"])
    start = datetime.today()

    print(f"\n📅 30-Day Multi-Channel Calendar — Brand: {brand} | Language: {lang.upper()}")
    print(f"{'='*75}\n")

    calendar = []
    for day_offset in range(30):
        date = start + timedelta(days=day_offset)
        day_name = date.strftime("%a")
        date_str = date.strftime("%Y-%m-%d (%a)")
        channels = CHANNEL_SCHEDULE.get(day_name, [("Instagram", "General post")])

        for channel, content_type in channels:
            # Pick copy starter based on content type keyword
            if "proof" in content_type.lower() or "testimonial" in content_type.lower():
                starter = starters["social_proof"][day_offset % len(starters["social_proof"])]
            elif "promo" in content_type.lower() or "offer" in content_type.lower() or "broadcast" in content_type.lower():
                starter = starters["promo"][day_offset % len(starters["promo"])]
            elif "poll" in content_type.lower() or "community" in content_type.lower() or "q&a" in content_type.lower():
                starter = starters["engagement"][day_offset % len(starters["engagement"])]
            else:
                starter = starters["educational"][day_offset % len(starters["educational"])]

            entry = {
                "date": date_str,
                "channel": channel,
                "content_type": content_type,
                "copy_starter": starter,
                "brand": brand,
            }
            calendar.append(entry)
            print(f"{date_str:<22} {channel:<25} {content_type}")
            print(f"   ✏️  Copy starter: \"{starter} {brand}...\"")

    print(f"\n{'='*75}")
    print(f"📊 CHANNEL DISTRIBUTION")
    from collections import Counter
    channel_counts = Counter(e["channel"] for e in calendar)
    for ch, cnt in sorted(channel_counts.items(), key=lambda x: -x[1]):
        print(f"  {ch:<25} {cnt:>2} posts")

    output = {"brand": brand, "language": lang, "calendar": calendar}
    with open("full_content_calendar.json", "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"\n💾 Saved to full_content_calendar.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/content_calendar.py <brand> [--lang zh|en|my]")
        sys.exit(1)
    brand = sys.argv[1]
    lang = "en"
    if "--lang" in sys.argv:
        idx = sys.argv.index("--lang")
        lang = sys.argv[idx + 1]
    generate_calendar(brand, lang)
