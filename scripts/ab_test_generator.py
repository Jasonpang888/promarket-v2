#!/usr/bin/env python3
"""
ab_test_generator.py — A/B test hypotheses + variants
Usage: python3 scripts/ab_test_generator.py <element> <current_copy>
"""

import sys
import json
import math


def calculate_sample_size(baseline_cr=0.05, min_effect=0.10, confidence=0.95, power=0.80):
    """Estimate sample size per variant for two-proportion z-test."""
    p1 = baseline_cr
    p2 = p1 * (1 + min_effect)
    z_alpha = 1.96 if confidence == 0.95 else 2.576
    z_beta = 0.84 if power == 0.80 else 1.28
    n = ((z_alpha + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2))) / ((p1 - p2) ** 2)
    return int(math.ceil(n))


TEST_TEMPLATES = {
    "headline": [
        {
            "name": "Benefit-led vs. Feature-led",
            "hypothesis": "If we lead with the outcome rather than the feature, visitors will better understand the value and click through at a higher rate.",
            "principle": "Outcome clarity / Customer-centric copy",
            "impact": 8, "confidence": 8, "ease": 9,
            "lift_estimate": "10–25%",
        },
        {
            "name": "Question vs. Statement",
            "hypothesis": "A question headline creates a curiosity gap that compels visitors to read more to find the answer.",
            "principle": "Curiosity gap / Zeigarnik effect",
            "impact": 6, "confidence": 7, "ease": 9,
            "lift_estimate": "5–15%",
        },
        {
            "name": "Specific number vs. Vague claim",
            "hypothesis": "Specific numbers ('3x faster') are more credible than vague superlatives ('significantly faster') and reduce cognitive scepticism.",
            "principle": "Specificity principle / Trust",
            "impact": 7, "confidence": 9, "ease": 9,
            "lift_estimate": "8–20%",
        },
        {
            "name": "Second-person vs. First-person CTA",
            "hypothesis": "Changing 'Get your free trial' to 'Get my free trial' creates stronger personal ownership and increases clicks.",
            "principle": "Psychological ownership",
            "impact": 5, "confidence": 7, "ease": 10,
            "lift_estimate": "5–12%",
        },
    ],
    "cta": [
        {
            "name": "Verb change (Start vs. Get vs. Try)",
            "hypothesis": "Lower-commitment verbs ('Try' or 'Explore') reduce anxiety for cold visitors and increase initial clicks.",
            "principle": "Commitment and consistency / Loss aversion",
            "impact": 7, "confidence": 8, "ease": 10,
            "lift_estimate": "8–15%",
        },
        {
            "name": "Specific CTA vs. Generic",
            "hypothesis": "'Get my free clinic audit' outperforms 'Learn more' because it makes the value exchange explicit.",
            "principle": "Value clarity",
            "impact": 9, "confidence": 9, "ease": 9,
            "lift_estimate": "15–35%",
        },
        {
            "name": "CTA button colour",
            "hypothesis": "A high-contrast CTA button (failing current brand colour) will increase visibility and click-through.",
            "principle": "Visual salience / Fitts's Law",
            "impact": 6, "confidence": 7, "ease": 8,
            "lift_estimate": "5–15%",
        },
        {
            "name": "CTA placement (sticky vs. in-content)",
            "hypothesis": "A sticky header CTA on long pages prevents the primary action from going out of view during scrolling.",
            "principle": "Friction reduction",
            "impact": 7, "confidence": 7, "ease": 5,
            "lift_estimate": "10–20%",
        },
    ],
    "social proof": [
        {
            "name": "Generic vs. Specific-result testimonial",
            "hypothesis": "Testimonials with specific outcomes ('Lost 8kg in 3 months') are more persuasive than vague praise ('Great clinic!').",
            "principle": "Social proof specificity",
            "impact": 8, "confidence": 9, "ease": 7,
            "lift_estimate": "10–30%",
        },
        {
            "name": "Review count above vs. below fold",
            "hypothesis": "Showing '⭐ 4.9 (127 reviews)' above the fold validates quality before the visitor invests time reading.",
            "principle": "Anchoring / Social proof",
            "impact": 7, "confidence": 8, "ease": 8,
            "lift_estimate": "8–18%",
        },
        {
            "name": "3 vs. 9 testimonials",
            "hypothesis": "More testimonials signal broader adoption but may create decision paralysis. Test 3 vs. 9 to find the optimal number.",
            "principle": "Social proof quantity vs. paradox of choice",
            "impact": 5, "confidence": 6, "ease": 8,
            "lift_estimate": "3–10%",
        },
    ],
    "form": [
        {
            "name": "3-field vs. 5-field form",
            "hypothesis": "Reducing form fields from 5 to 3 (name, email, phone) removes friction and increases form completion.",
            "principle": "Friction reduction / Cognitive load",
            "impact": 9, "confidence": 9, "ease": 7,
            "lift_estimate": "20–50%",
        },
        {
            "name": "Single-step vs. Multi-step form",
            "hypothesis": "A multi-step form ('Step 1 of 3') feels shorter per step and uses commitment to pull users through to completion.",
            "principle": "Foot-in-the-door / Commitment",
            "impact": 7, "confidence": 7, "ease": 4,
            "lift_estimate": "10–25%",
        },
    ],
    "pricing": [
        {
            "name": "Annual toggle default ON vs. OFF",
            "hypothesis": "Defaulting to annual pricing (higher total, lower monthly rate) anchors the monthly comparison and increases plan upgrades.",
            "principle": "Anchoring / Decoy effect",
            "impact": 8, "confidence": 8, "ease": 7,
            "lift_estimate": "10–25% plan upgrade",
        },
        {
            "name": "Outcome-named plans vs. tier-named plans",
            "hypothesis": "'Launch / Scale / Dominate' plan names signal what the customer becomes rather than what they pay for.",
            "principle": "Identity-based messaging",
            "impact": 6, "confidence": 6, "ease": 8,
            "lift_estimate": "5–15%",
        },
    ],
    "default": [
        {
            "name": "A vs. B variant",
            "hypothesis": "If we change [element], the target metric will improve because it better aligns with visitor intent and reduces friction.",
            "principle": "Friction reduction",
            "impact": 6, "confidence": 6, "ease": 7,
            "lift_estimate": "5–15%",
        },
    ],
}


def generate_tests(element, current_copy):
    templates = TEST_TEMPLATES.get(element.lower(), TEST_TEMPLATES["default"])
    sample_n = calculate_sample_size()

    print(f"\n🧪 A/B Test Generator — Element: {element}")
    print(f"Current: {current_copy!r}")
    print(f"{'='*70}\n")

    tests = []
    for i, t in enumerate(templates, 1):
        ice = round((t["impact"] + t["confidence"] + t["ease"]) / 3, 1)
        effort = "Low" if t["ease"] >= 8 else "Medium" if t["ease"] >= 5 else "High"

        print(f"TEST {i} — {t['name']}")
        print(f"ICE Score: {ice:.1f}/10 | Effort: {effort} | Expected Lift: {t['lift_estimate']}")
        print(f"{'─'*65}")
        print(f"Hypothesis: {t['hypothesis']}")
        print(f"Psychology: {t['principle']}")
        print(f"Control: {current_copy!r}")
        print(f"Sample size per variant: ~{sample_n:,} (at 5% CR, 10% MDE, 95% confidence)")
        print()

        tests.append({
            "rank": i,
            "name": t["name"],
            "ice_score": ice,
            "effort": effort,
            "lift_estimate": t["lift_estimate"],
            "hypothesis": t["hypothesis"],
            "principle": t["principle"],
            "control": current_copy,
            "sample_size_per_variant": sample_n,
        })

    # Sort by ICE
    tests.sort(key=lambda x: x["ice_score"], reverse=True)

    print(f"{'='*70}")
    print("📊 PRIORITISED TEST BACKLOG (by ICE score)")
    print(f"{'Rank':<6} {'Test Name':<35} {'ICE':>5} {'Effort':<8} {'Lift Est.'}")
    print("─" * 70)
    for i, t in enumerate(tests, 1):
        print(f"{i:<6} {t['name'][:34]:<35} {t['ice_score']:>5.1f} {t['effort']:<8} {t['lift_estimate']}")

    output = {"element": element, "current_copy": current_copy, "tests": tests}
    with open("ab_tests.json", "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n💾 Saved to ab_tests.json")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 scripts/ab_test_generator.py <element> <current_copy>")
        print("Elements: headline / cta / social proof / form / pricing")
        sys.exit(1)
    element = sys.argv[1]
    current_copy = " ".join(sys.argv[2:])
    generate_tests(element, current_copy)
