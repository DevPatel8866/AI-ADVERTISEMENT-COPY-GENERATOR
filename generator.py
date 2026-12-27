"""
generator.py
------------
Generates platform-specific headlines, body copy, and Calls To Action (CTAs)
using user-provided product information and reusable templates.
"""

from platform_config import get_platform_config
from templates import (
    HEADLINE_TEMPLATES,
    BODY_TEMPLATES,
    CTA_LIBRARY,
    CATEGORY_CTA_MAP,
)
from nlp_processor import parse_user_keywords, integrate_keywords


def _clean_field(value, default=""):
    """Strip whitespace from a form field and return default if empty."""
    if value is None:
        return default
    cleaned = str(value).strip()
    return cleaned if cleaned else default


def _prepare_context(data):
    """Prepare a clean dictionary of product fields for template formatting."""
    return {
        "product": _clean_field(data.get("product_name"), "Our Solution"),
        "category": _clean_field(data.get("category"), "Digital"),
        "benefit": _clean_field(data.get("main_benefit"), "better results"),
        "audience": _clean_field(data.get("target_audience"), "professionals"),
        "problem": _clean_field(data.get("problem_solved"), "daily challenges"),
        "features": _clean_field(data.get("features"), "smart tools"),
        "offer": _clean_field(data.get("offer"), ""),
        "tone": _clean_field(data.get("tone"), "Professional"),
        "platform": _clean_field(data.get("platform"), "Google Ads"),
        "keywords": parse_user_keywords(_clean_field(data.get("keywords"), "")),
    }


def generate_headline(data, style=None, variant_index=0):
    """Generate a headline using the specified or platform-preferred style."""
    ctx = _prepare_context(data)
    config = get_platform_config(ctx["platform"])
    preferred_styles = config["preferred_categories"]

    if style and style in HEADLINE_TEMPLATES:
        chosen_style = style
    else:
        chosen_style = preferred_styles[variant_index % len(preferred_styles)]

    templates_list = HEADLINE_TEMPLATES[chosen_style]
    template = templates_list[variant_index % len(templates_list)]
    headline = template.format(**ctx)
    return headline, chosen_style


def generate_body(data, style=None, variant_index=0):
    """Generate advertisement body copy without inventing fake claims."""
    ctx = _prepare_context(data)
    config = get_platform_config(ctx["platform"])
    preferred_styles = config["preferred_body_styles"]

    if style and style in BODY_TEMPLATES:
        chosen_style = style
    elif ctx["offer"] and variant_index == 1:
        chosen_style = "offer_based"
    else:
        chosen_style = preferred_styles[variant_index % len(preferred_styles)]

    # Avoid offer_based template if user did not provide an offer
    if chosen_style == "offer_based" and not ctx["offer"]:
        chosen_style = "feature_benefit"

    templates_list = BODY_TEMPLATES[chosen_style]
    template = templates_list[variant_index % len(templates_list)]
    body = template.format(**ctx)
    return body, chosen_style


def select_cta(data, variant_index=0):
    """Select a suitable Call To Action based on category and tone."""
    ctx = _prepare_context(data)
    category_lower = ctx["category"].lower()

    matched_ctas = []
    for key, ctas in CATEGORY_CTA_MAP.items():
        if key in category_lower:
            matched_ctas = ctas
            break

    if not matched_ctas:
        matched_ctas = ["Get Started", "Learn More", "Sign Up Now"]

    # Ensure variant_index picks a distinct CTA from matched or library
    if variant_index < len(matched_ctas):
        return matched_ctas[variant_index]
    return CTA_LIBRARY[variant_index % len(CTA_LIBRARY)]


def generate_ad(data, headline_style=None, body_style=None, variant_index=0):
    """
    Generate a complete raw advertisement (headline, body, CTA, keywords used)
    for the selected platform.
    """
    ctx = _prepare_context(data)
    headline, h_style = generate_headline(data, style=headline_style, variant_index=variant_index)
    body, b_style = generate_body(data, style=body_style, variant_index=variant_index)
    cta = select_cta(data, variant_index=variant_index)

    # Integrate user keywords naturally into the body copy
    body_with_kw, used_keywords = integrate_keywords(body, ctx["keywords"], max_keywords=2)

    return {
        "platform": ctx["platform"],
        "tone": ctx["tone"],
        "headline": headline,
        "headline_style": h_style,
        "description": body_with_kw,
        "body_style": b_style,
        "cta": cta,
        "keywords_used": used_keywords,
    }
