#!/usr/bin/env python3
"""
persona_builder.py — ICP persona profile generator
Usage: python3 scripts/persona_builder.py <niche> [--market MY|SG|CN|US|AU]
"""

import sys
import json

MARKET_DEFAULTS = {
    "MY": {
        "currency": "MYR",
        "country": "Malaysia",
        "cities": ["Kuala Lumpur", "Petaling Jaya", "Johor Bahru", "Penang", "Klang"],
        "languages": ["English", "Bahasa Malaysia", "Mandarin"],
        "payment": ["FPX", "DuitNow", "GrabPay", "Touch 'n Go eWallet", "Credit card"],
        "social": ["Instagram", "TikTok", "Facebook", "YouTube", "XHS (小红书)", "WhatsApp"],
        "income_low": "MYR 3,000–5,000/mo",
        "income_mid": "MYR 6,000–12,000/mo",
        "income_high": "MYR 15,000+/mo",
    },
    "SG": {
        "currency": "SGD",
        "country": "Singapore",
        "cities": ["Central", "East", "West", "North", "Jurong"],
        "languages": ["English", "Mandarin", "Malay", "Tamil"],
        "payment": ["PayNow", "GrabPay", "Credit card", "Nets"],
        "social": ["Instagram", "LinkedIn", "TikTok", "Facebook", "YouTube"],
        "income_low": "SGD 3,000–5,000/mo",
        "income_mid": "SGD 6,000–12,000/mo",
        "income_high": "SGD 15,000+/mo",
    },
    "US": {
        "currency": "USD",
        "country": "United States",
        "cities": ["New York", "Los Angeles", "Chicago", "Austin", "Miami"],
        "languages": ["English"],
        "payment": ["Credit card", "PayPal", "Apple Pay", "Google Pay"],
        "social": ["Instagram", "LinkedIn", "X (Twitter)", "TikTok", "YouTube"],
        "income_low": "$40,000–$65,000/yr",
        "income_mid": "$75,000–$120,000/yr",
        "income_high": "$150,000+/yr",
    },
}

NICHE_PERSONAS = {
    "clinic": [
        {
            "name": "Sarah Tan", "title": "Working Mum, 35",
            "pain": "juggling work + family health, wants convenient appointments, trusts recommendations",
            "trigger": "Child is sick or she has persistent pain she's been ignoring",
            "channel": "WhatsApp, Facebook, word of mouth",
            "objection": "Is this clinic good enough? Can I trust the doctor?",
        },
        {
            "name": "David Lim", "title": "Executive, 45",
            "pain": "no time to manage health, wants fast diagnosis, not interested in long waits",
            "trigger": "Annual health screening reminder or symptom that won't go away",
            "channel": "Google Search, LinkedIn, referral",
            "objection": "How long is the wait? Can I book online?",
        },
        {
            "name": "Ahmad Razif", "title": "Self-employed, 30",
            "pain": "no corporate insurance, cost-sensitive, uses clinic only when necessary",
            "trigger": "Acute illness or mandatory health check for business licence",
            "channel": "TikTok, Instagram, Google Maps",
            "objection": "How much will this cost? Do you accept Peka B40?",
        },
    ],
    "saas": [
        {
            "name": "Jamie Chen", "title": "Marketing Manager, 32",
            "pain": "too many tools, can't prove ROI to boss, team moves too slow",
            "trigger": "Quarter-end review where metrics disappoint, or new budget cycle",
            "channel": "LinkedIn, G2, peer referral",
            "objection": "We already use X. Why switch? How long to onboard?",
        },
        {
            "name": "Priya Krishnan", "title": "Startup Founder, 29",
            "pain": "limited budget, wears too many hats, needs things that just work",
            "trigger": "Scaling pains — the manual workaround breaks at 50 customers",
            "channel": "Product Hunt, Twitter/X, founder communities",
            "objection": "Will this scale with us? What's the price as we grow?",
        },
    ],
    "ecommerce": [
        {
            "name": "Lisa Wong", "title": "Online Shopper, 27",
            "pain": "can't find trustworthy products, worried about fakes, wants fast delivery",
            "trigger": "Seeing an influencer use the product or a friend recommending it",
            "channel": "Instagram, TikTok, Shopee, Lazada",
            "objection": "Is this legit? What if I don't like it? How fast is shipping?",
        },
        {
            "name": "Kevin Ng", "title": "Value-Conscious Shopper, 40",
            "pain": "wants quality at fair price, sceptical of marketing claims",
            "trigger": "Comparison shopping or seeing a limited-time deal",
            "channel": "Google Shopping, Facebook, price comparison sites",
            "objection": "Why is it this price? Are there hidden fees? Is it worth it?",
        },
    ],
}

DEFAULT_PERSONAS = [
    {
        "name": "Alex Morgan", "title": "Primary Buyer, 34",
        "pain": "frustrated with current solution, looking for something better",
        "trigger": "Pain point reaches critical mass or deadline approaches",
        "channel": "Google, social media, referral",
        "objection": "Can I trust this? Is it worth the price?",
    },
    {
        "name": "Jordan Lee", "title": "Budget-Conscious Buyer, 28",
        "pain": "needs the solution but constrained by budget or approval process",
        "trigger": "Promotion, trial offer, or social proof from peer",
        "channel": "Social media, review sites, word of mouth",
        "objection": "Can I afford this? Will it actually work for me?",
    },
    {
        "name": "Casey Tan", "title": "Power User / Advocate, 41",
        "pain": "expert who knows what they want and won't settle for less",
        "trigger": "Sees a specific feature or case study that matches their exact need",
        "channel": "LinkedIn, industry communities, direct search",
        "objection": "Does it integrate with what I use? Who else in my industry uses it?",
    },
]


def build_personas(niche, market_code="MY"):
    market = MARKET_DEFAULTS.get(market_code.upper(), MARKET_DEFAULTS["MY"])
    personas = NICHE_PERSONAS.get(niche.lower(), DEFAULT_PERSONAS)

    print(f"\n👥 Persona Builder — Niche: {niche} | Market: {market['country']}")
    print(f"{'='*65}\n")

    output_personas = []
    for i, p in enumerate(personas, 1):
        print(f"## PERSONA {i}: {p['name']}, {p['title']}")
        print(f"{'─'*65}")
        print(f"📍 Location: {market['cities'][i % len(market['cities'])]}, {market['country']}")
        print(f"💰 Income: {market['income_mid']}")
        print(f"🗣️  Languages: {' / '.join(market['languages'][:2])}")
        print(f"\n😫 Core Pain: {p['pain']}")
        print(f"⚡ Buying Trigger: {p['trigger']}")
        print(f"📱 Best Channels: {p['channel']}")
        print(f"🤔 Key Objection: {p['objection']}")
        print(f"💳 Payment Preference: {market['payment'][0]} / {market['payment'][1]}")
        print(f"\n📢 Social Platforms: {', '.join(market['social'][:4])}")
        print()

        output_personas.append({
            "name": p["name"],
            "title": p["title"],
            "location": f"{market['cities'][i % len(market['cities'])]}, {market['country']}",
            "income": market["income_mid"],
            "core_pain": p["pain"],
            "buying_trigger": p["trigger"],
            "best_channels": p["channel"],
            "key_objection": p["objection"],
            "payment_preference": market["payment"][:2],
            "social_platforms": market["social"][:4],
        })

    output = {"niche": niche, "market": market_code, "personas": output_personas}
    with open("persona_data.json", "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"💾 Saved to persona_data.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/persona_builder.py <niche> [--market MY|SG|CN|US|AU]")
        sys.exit(1)
    niche = sys.argv[1]
    market = "MY"
    if "--market" in sys.argv:
        idx = sys.argv.index("--market")
        market = sys.argv[idx + 1]
    build_personas(niche, market)
