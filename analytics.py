"""
analytics.py
------------
Computes real-time advertisement analytics from JSON storage using Pandas.
Never generates fake statistics; returns empty-state structures when no data exists.
"""

from collections import Counter
import pandas as pd
from storage import load_ads


def get_analytics_summary():
    """Return comprehensive analytics for the Dashboard and Analytics pages."""
    ads = load_ads()
    if not ads:
        return {
            "has_data": False,
            "total_ads": 0,
            "total_variations": 0,
            "average_ctr_score": 0.0,
            "most_used_platform": "N/A",
            "highest_scoring_ad": None,
            "platform_labels": [],
            "platform_values": [],
            "ctr_buckets": {"< 50": 0, "50 - 69": 0, "70 - 84": 0, "85 - 100": 0},
            "activity_labels": [],
            "activity_values": [],
            "top_keywords": [],
            "recent_ads": [],
        }

    df = pd.DataFrame(ads)
    total_ads = int(len(df))
    total_variations = total_ads * 3  # Each generation produces 3 A/B variants
    average_ctr_score = round(float(df["estimated_ctr_score"].mean()), 1)

    platform_counts = df["platform"].value_counts()
    most_used_platform = str(platform_counts.index[0])

    best_idx = df["estimated_ctr_score"].idxmax()
    highest_scoring_ad = df.loc[best_idx].to_dict()

    # CTR score distribution buckets
    scores = df["estimated_ctr_score"].tolist()
    ctr_buckets = {
        "< 50": sum(1 for s in scores if s < 50),
        "50 - 69": sum(1 for s in scores if 50 <= s < 70),
        "70 - 84": sum(1 for s in scores if 70 <= s < 85),
        "85 - 100": sum(1 for s in scores if s >= 85),
    }

    # Activity by date
    df["date"] = df["timestamp"].astype(str).str.slice(0, 10)
    date_counts = df["date"].value_counts().sort_index()

    # Top keywords
    kw_counter = Counter()
    if "keywords_used" in df.columns:
        for kw_list in df["keywords_used"].dropna():
            if isinstance(kw_list, list):
                for kw in kw_list:
                    kw_counter[kw] += 1

    recent_ads = list(reversed(ads))[:6]

    return {
        "has_data": True,
        "total_ads": total_ads,
        "total_variations": total_variations,
        "average_ctr_score": average_ctr_score,
        "most_used_platform": most_used_platform,
        "highest_scoring_ad": highest_scoring_ad,
        "platform_labels": list(platform_counts.index),
        "platform_values": [int(v) for v in platform_counts.values],
        "ctr_buckets": ctr_buckets,
        "activity_labels": list(date_counts.index),
        "activity_values": [int(v) for v in date_counts.values],
        "top_keywords": kw_counter.most_common(6),
        "recent_ads": recent_ads,
    }
