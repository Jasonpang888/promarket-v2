#!/usr/bin/env python3
"""
hook_library.py — Hook templates by vertical
Usage: python3 scripts/hook_library.py <topic> [--format short|long]
"""

import sys
import json
import random

HOOK_TEMPLATES = {
    "short": [
        "Stop doing [X].",
        "The real reason [common belief] is wrong.",
        "I got [result] in [timeframe]. Here's what I did.",
        "[N] things nobody tells you about [topic].",
        "POV: You've been [doing X] for years and didn't know [Y].",
        "Why [popular advice] actually [negative outcome].",
        "This [thing] changed how I [verb] forever.",
        "If you're still doing [old way], you're losing [valuable thing].",
        "[Shocking stat] about [topic]. Let that sink in.",
        "The [topic] tip that saved me [time/money/pain].",
        "Nobody talks about [hidden truth] in [industry].",
        "Hot take: [controversial but defensible claim].",
    ],
    "long": [
        "I used to [painful situation]. Then I discovered [solution]. Here's the exact [N]-step process I used to [result].",
        "In [timeframe], I went from [bad state] to [good state]. The secret wasn't [what people think]. It was [unexpected insight].",
        "Most [target audience] are [doing X wrong]. I know because I was too. Until [turning point]. Here's what I learned.",
        "Everyone says [common advice]. But after [experience/research], I found the opposite is true. Here's why.",
        "If you want [desired outcome], stop [common mistake] and start [better approach]. I'll show you exactly how.",
        "The [industry] industry doesn't want you to know this. But [truth] means you can [benefit] without [limitation].",
        "I spent [time/money] learning [topic] the hard way. These are the [N] things I wish someone told me on day one.",
        "3 years ago, [problem]. Today, [result]. The only thing that changed: [key insight]. Thread 🧵",
    ],
}

TOPIC_ADAPTATIONS = {
    "clinic": {
        "placeholder_X": "ignoring that symptom",
        "placeholder_result": "50 5-star reviews",
        "placeholder_insight": "patient follow-up system",
        "vertical": "Healthcare",
    },
    "saas": {
        "placeholder_X": "building features nobody asked for",
        "placeholder_result": "100 paying customers",
        "placeholder_insight": "customer development interviews",
        "vertical": "SaaS",
    },
    "marketing": {
        "placeholder_X": "posting every day without a strategy",
        "placeholder_result": "3x our lead volume",
        "placeholder_insight": "customer persona research",
        "vertical": "Marketing",
    },
    "ecommerce": {
        "placeholder_X": "competing on price alone",
        "placeholder_result": "40% repeat purchase rate",
        "placeholder_insight": "post-purchase email sequence",
        "vertical": "E-commerce",
    },
    "default": {
        "placeholder_X": "the wrong approach",
        "placeholder_result": "measurable results",
        "placeholder_insight": "a simple system",
        "vertical": "Business",
    },
}


def generate_hooks(topic, fmt="short"):
    adaptations = TOPIC_ADAPTATIONS.get(topic.lower(), TOPIC_ADAPTATIONS["default"])
    templates = HOOK_TEMPLATES.get(fmt, HOOK_TEMPLATES["short"])

    print(f"\n🎣 Hook Library — Topic: {topic} | Format: {fmt}")
    print(f"{'='*65}\n")

    hooks = []
    for i, template in enumerate(templates, 1):
        hook = (template
                .replace("[X]", adaptations["placeholder_X"])
                .replace("[result]", adaptations["placeholder_result"])
                .replace("[insight]", adaptations["placeholder_insight"])
                .replace("[topic]", topic)
                .replace("[industry]", adaptations["vertical"])
                .replace("[target audience]", f"{adaptations['vertical']} professionals")
                .replace("[timeframe]", "90 days")
                .replace("[N]", str(random.choice([3, 5, 7, 10])))
                .replace("[time/money]", "6 months and $10,000")
                .replace("[bad state]", "zero clients")
                .replace("[good state]", f"consistent {adaptations['placeholder_result']}")
                .replace("[turning point]", "one conversation with a mentor")
                .replace("[benefit]", "grow faster")
                .replace("[limitation]", "burning out")
                .replace("[common mistake]", adaptations["placeholder_X"])
                .replace("[better approach]", adaptations["placeholder_insight"])
                .replace("[common advice]", "you need a huge budget")
                .replace("[truth]", "consistency beats budget")
                .replace("[common belief]", "more features = more sales")
                .replace("[experience/research]", "testing 200+ campaigns")
                .replace("[negative outcome]", "kills your conversions")
                .replace("[thing]", "one framework")
                .replace("[verb]", "approach marketing")
                .replace("[valuable thing]", "time and money")
                .replace("[painful situation]", "struggling to get clients")
                .replace("[solution]", adaptations["placeholder_insight"])
                .replace("[hidden truth]", "the 80/20 of real growth")
                .replace("[popular advice]", "hustle 24/7")
                .replace("[key insight]", adaptations["placeholder_insight"])
                .replace("[problem]", "no strategy, no results")
                .replace("[Shocking stat]", "80% of [topic] fails within 90 days"))

        hooks.append(hook)
        print(f"Hook #{i}:")
        print(f"  {hook}")
        print()

    print(f"\n💡 TIP: The best hook for your brand voice:")
    print(f"  - Clinic/Healthcare: Use 'POV' or patient-story hooks")
    print(f"  - SaaS/B2B: Use data-driven or 'hot take' hooks")
    print(f"  - E-commerce: Use transformation or result-first hooks")

    output = {"topic": topic, "format": fmt, "hooks": hooks}
    with open("hooks.json", "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n💾 Saved to hooks.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/hook_library.py <topic> [--format short|long]")
        sys.exit(1)
    topic = sys.argv[1]
    fmt = "short"
    if "--format" in sys.argv:
        idx = sys.argv.index("--format")
        fmt = sys.argv[idx + 1]
    generate_hooks(topic, fmt)
