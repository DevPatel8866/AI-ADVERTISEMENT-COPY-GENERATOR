"""
storage.py
----------
Manages JSON-based local storage for generated advertisements and computes
statistics using Pandas (no database required).
"""

import json
import os
from datetime import datetime
import pandas as pd

BASE_DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "generated_ads.json")
DATA_FILE = "/tmp/generated_ads.json" if os.environ.get("VERCEL") else BASE_DATA_FILE


def _ensure_data_file():
    """Create the data directory and JSON file if they do not exist."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)


def load_ads():
    """Safely load all stored advertisement records from JSON."""
    _ensure_data_file()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_ad_record(product_name, best_variant):
    """Save a generated advertisement record to the JSON storage file."""
    ads = load_ads()
    record = {
        "id": len(ads) + 1,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "product_name": product_name,
        "platform": best_variant["platform"],
        "tone": best_variant.get("tone", "Professional"),
        "headline": best_variant["headline"],
        "description": best_variant["description"],
        "cta": best_variant["cta"],
        "keywords_used": best_variant.get("keywords_used", []),
        "estimated_ctr_score": best_variant["estimated_ctr_score"],
    }
    ads.append(record)
    _ensure_data_file()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(ads, f, indent=2)
    return record


def search_ads(query="", platform_filter=""):
    """Filter saved advertisements by search query and/or platform."""
    ads = list(reversed(load_ads()))
    if platform_filter:
        ads = [a for a in ads if a.get("platform") == platform_filter]
    if query:
        q = query.lower().strip()
        ads = [
            a for a in ads
            if q in a.get("product_name", "").lower()
            or q in a.get("headline", "").lower()
            or q in a.get("description", "").lower()
        ]
    return ads


def delete_ad(ad_id):
    """Delete a saved advertisement by its ID."""
    ads = load_ads()
    updated = [a for a in ads if a.get("id") != ad_id]
    if len(updated) == len(ads):
        return False
    _ensure_data_file()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(updated, f, indent=2)
    return True


def get_statistics():
    """
    Use Pandas to compute summary statistics from stored advertisements:
    - Total advertisements generated
    - Count per platform
    - Average estimated CTR score
    - Highest-scoring generated advertisement
    """
    ads = load_ads()
    if not ads:
        return {
            "total_ads": 0,
            "platform_counts": {},
            "average_ctr_score": 0.0,
            "highest_scoring_ad": None,
        }

    df = pd.DataFrame(ads)
    total_ads = int(len(df))
    platform_counts = df["platform"].value_counts().to_dict()
    average_ctr_score = round(float(df["estimated_ctr_score"].mean()), 1)

    best_idx = df["estimated_ctr_score"].idxmax()
    best_row = df.loc[best_idx].to_dict()

    return {
        "total_ads": total_ads,
        "platform_counts": platform_counts,
        "average_ctr_score": average_ctr_score,
        "highest_scoring_ad": best_row,
    }
