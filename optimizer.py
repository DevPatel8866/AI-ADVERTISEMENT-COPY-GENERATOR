"""
optimizer.py
------------
Handles character count validation, intelligent word-boundary truncation,
rule-based estimated CTR (content attractiveness) scoring, and A/B testing.
"""

import re
from platform_config import get_platform_config
from generator import generate_ad
from nlp_processor import detect_emotional_triggers, detect_power_words


def smart_truncate(text, limit):
    """
    Truncate text at a word boundary so it never exceeds `limit` characters.
    Appends '...' when truncated.
    """
    if not text:
        return ""
    text = text.strip()
    if len(text) <= limit:
        return text

    if limit <= 3:
        return text[:limit]

    cutoff = limit - 3
    truncated = text[:cutoff]
    if " " in truncated:
        truncated = truncated.rsplit(" ", 1)[0]
    truncated = truncated.rstrip(" ,.;:-!?")
    result = f"{truncated}..."
    return result[:limit]


def calculate_ctr_score(
    headline,
    description,
    keywords_used,
    emotional_triggers,
    power_words,
    headline_limit,
    description_limit,
):
    """
    Rule-based estimated content attractiveness score (0-100).
    Note: This is a heuristic rule-based score, not a real CTR prediction
    model trained on live advertising campaign data.
    """
    score = 20  # Base score for a valid, complete advertisement
    reasons = ["Base score (+20) for complete ad structure"]

    # 1. Power words (up to +20)
    pw_points = min(len(power_words) * 5, 20)
    if pw_points > 0:
        score += pw_points
        reasons.append(f"Power words detected ({len(power_words)}): +{pw_points}")

    # 2. Emotional triggers (up to +24)
    et_points = min(len(emotional_triggers) * 6, 24)
    if et_points > 0:
        score += et_points
        reasons.append(f"Emotional triggers ({len(emotional_triggers)} categories): +{et_points}")

    # 3. Numbers present (+8)
    combined_text = f"{headline} {description}"
    if re.search(r"\d+", combined_text):
        score += 8
        reasons.append("Contains specific numbers/figures: +8")

    # 4. Question mark in headline or description (+8)
    if "?" in combined_text:
        score += 8
        reasons.append("Uses engaging question format: +8")

    # 5. Keyword relevance (up to +15)
    kw_points = min(len(keywords_used) * 5, 15)
    if kw_points > 0:
        score += kw_points
        reasons.append(f"Relevant keywords integrated ({len(keywords_used)}): +{kw_points}")

    # 6. Length utilization (+5)
    h_ratio = len(headline) / max(headline_limit, 1)
    d_ratio = len(description) / max(description_limit, 1)
    if 0.4 <= h_ratio <= 1.0 and 0.4 <= d_ratio <= 1.0:
        score += 5
        reasons.append("Well-balanced length within platform limits: +5")

    final_score = min(max(score, 0), 100)
    return final_score, reasons


def optimize_ad(raw_ad):
    """
    Validate character limits, apply smart truncation, run NLP analysis,
    and compute the estimated content attractiveness score.
    """
    config = get_platform_config(raw_ad["platform"])
    h_limit = config["headline_limit"]
    d_limit = config["description_limit"]

    headline = smart_truncate(raw_ad["headline"], h_limit)
    description = smart_truncate(raw_ad["description"], d_limit)
    combined = f"{headline} {description} {raw_ad['cta']}"

    triggers = detect_emotional_triggers(combined)
    power_words = detect_power_words(combined)

    score, explanation = calculate_ctr_score(
        headline=headline,
        description=description,
        keywords_used=raw_ad.get("keywords_used", []),
        emotional_triggers=triggers,
        power_words=power_words,
        headline_limit=h_limit,
        description_limit=d_limit,
    )

    return {
        "platform": raw_ad["platform"],
        "platform_tone": config["tone"],
        "tone": raw_ad["tone"],
        "headline": headline,
        "headline_char_count": len(headline),
        "headline_limit": h_limit,
        "description": description,
        "description_char_count": len(description),
        "description_limit": d_limit,
        "cta": raw_ad["cta"],
        "keywords_used": raw_ad.get("keywords_used", []),
        "emotional_triggers": triggers,
        "power_words": power_words,
        "estimated_ctr_score": score,
        "score_explanation": explanation,
    }


def generate_ab_variants(data):
    """
    Generate three distinct A/B testing variants (Variant A, Variant B, Variant C),
    score each one, and mark the highest-scoring variant.
    """
    variant_configs = [
        ("Variant A", None, None, 0),
        ("Variant B", "question", "feature_benefit", 1),
        ("Variant C", "urgency", "general_promotional", 2),
    ]

    variants = []
    for label, h_style, b_style, idx in variant_configs:
        raw = generate_ad(data, headline_style=h_style, body_style=b_style, variant_index=idx)
        optimized = optimize_ad(raw)
        optimized["variant_name"] = label
        optimized["is_best"] = False
        variants.append(optimized)

    best_variant = max(variants, key=lambda v: v["estimated_ctr_score"])
    best_variant["is_best"] = True

    return variants
