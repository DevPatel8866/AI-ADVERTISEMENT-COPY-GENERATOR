"""
platform_config.py
------------------
Stores configurable settings for each supported advertising platform.

Note: The character limits below are initial configurable limits defined
for this internship project (AI-CM-004) and are not presented as verified
current official platform specifications.
"""

PLATFORM_CONFIGS = {
    "Google Ads": {
        "headline_limit": 30,
        "description_limit": 90,
        "tone": "Direct, action-oriented, and keyword-focused",
        "structure": "Concise headline + clear value proposition",
        "preferred_categories": ["action", "benefit", "urgency"],
        "preferred_body_styles": ["problem_solution", "feature_benefit"],
    },
    "Facebook Ads": {
        "headline_limit": 40,
        "description_limit": 125,
        "tone": "Engaging, conversational, and benefit-driven",
        "structure": "Attention hook + relatable benefit + clear CTA",
        "preferred_categories": ["benefit", "question", "social_proof"],
        "preferred_body_styles": ["problem_solution", "general_promotional", "offer_based"],
    },
    "Instagram Ads": {
        "headline_limit": 40,
        "description_limit": 125,
        "tone": "Energetic, modern, and relatable",
        "structure": "Punchy hook + lifestyle benefit + action CTA",
        "preferred_categories": ["urgency", "benefit", "question"],
        "preferred_body_styles": ["feature_benefit", "offer_based", "general_promotional"],
    },
    "LinkedIn Ads": {
        "headline_limit": 70,
        "description_limit": 100,
        "tone": "Professional, authoritative, and value-focused",
        "structure": "Industry-relevant headline + measurable value + professional CTA",
        "preferred_categories": ["professional", "benefit", "question"],
        "preferred_body_styles": ["feature_benefit", "statistics_based", "problem_solution"],
    },
    "Display Ads": {
        "headline_limit": 30,
        "description_limit": 90,
        "tone": "Punchy, high-impact, and concise",
        "structure": "Short bold hook + crisp benefit",
        "preferred_categories": ["urgency", "action", "benefit"],
        "preferred_body_styles": ["general_promotional", "offer_based"],
    },
}


def get_supported_platforms():
    """Return a list of all supported advertising platform names."""
    return list(PLATFORM_CONFIGS.keys())


def is_valid_platform(platform_name):
    """Check whether the given platform name is supported."""
    return platform_name in PLATFORM_CONFIGS


def get_platform_config(platform_name):
    """
    Return the configuration dictionary for a given platform.
    Raises ValueError if the platform is not supported.
    """
    if not is_valid_platform(platform_name):
        supported = ", ".join(get_supported_platforms())
        raise ValueError(
            f"Unsupported platform '{platform_name}'. Supported platforms: {supported}"
        )
    return PLATFORM_CONFIGS[platform_name]
