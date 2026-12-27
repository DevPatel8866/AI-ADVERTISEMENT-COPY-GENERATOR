"""
app.py
------
Main Flask web application for AdCraft AI — AI Advertisement Copy Generator
(Internship Task ID: AI-CM-004 | Data Alcott Systems).
"""

import json
import os
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    Response,
    session,
)
from platform_config import get_supported_platforms, PLATFORM_CONFIGS
from optimizer import generate_ab_variants
from storage import save_ad_record, search_ads, delete_ad
from analytics import get_analytics_summary

app = Flask(__name__)
app.secret_key = "ai-cm-004-adcraft-ai-secret-key"

TEMPLATES_JSON = os.path.join(os.path.dirname(__file__), "data", "ad_templates.json")


def _load_preset_templates():
    """Load curated advertisement templates from JSON."""
    try:
        with open(TEMPLATES_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []


@app.route("/", methods=["GET"])
def index():
    """Render the editorial SaaS landing page with interactive demo."""
    platforms = get_supported_platforms()
    summary = get_analytics_summary()
    return render_template(
        "index.html",
        platforms=platforms,
        platform_configs=PLATFORM_CONFIGS,
        summary=summary,
    )


@app.route("/dashboard", methods=["GET"])
def dashboard():
    """Render the SaaS Dashboard."""
    summary = get_analytics_summary()
    return render_template("dashboard.html", summary=summary)


@app.route("/features", methods=["GET"])
def features_page():
    """Render the dedicated Features page."""
    return render_template("features.html")


@app.route("/platforms", methods=["GET"])
def platforms_page():
    """Render the dedicated Platforms page."""
    platforms = get_supported_platforms()
    return render_template("platforms.html", platforms=platforms, platform_configs=PLATFORM_CONFIGS)


@app.route("/how-it-works", methods=["GET"])
def how_it_works_page():
    """Render the dedicated How It Works page."""
    return render_template("how_it_works.html")


@app.route("/api/preview-sample", methods=["POST"])
def api_preview_sample():
    """Live JSON endpoint for the interactive landing page demo."""
    payload = request.get_json(silent=True) or {}
    platform = payload.get("platform", "Google Ads")
    tone = payload.get("tone", "Professional")
    sample_data = {
        "product_name": "PyMaster Bootcamp",
        "category": "Python Programming Course",
        "main_benefit": "Job-Ready Coding Skills",
        "target_audience": "B.Tech IT Students",
        "problem_solved": "lack of practical coding experience",
        "features": "live projects and mentor support",
        "keywords": "Python, coding, career",
        "offer": "20% Early Bird Discount",
        "platform": platform,
        "tone": tone,
    }
    variants = generate_ab_variants(sample_data)
    return {"variants": variants}


@app.route("/create", methods=["GET"])
def create_ad():
    """Render the 2-column Advertisement Creation Studio with live preview."""
    platforms = get_supported_platforms()
    template_id = request.args.get("template_id", "")
    platform_arg = request.args.get("platform", "")
    prefill = {}
    if template_id:
        for tpl in _load_preset_templates():
            if tpl["id"] == template_id:
                prefill = dict(tpl)
                break
    if platform_arg and platform_arg in platforms:
        prefill["platform"] = platform_arg
    return render_template(
        "create_ad.html",
        platforms=platforms,
        platform_configs=PLATFORM_CONFIGS,
        prefill=prefill,
    )


@app.route("/generate", methods=["POST"])
def generate():
    """Generate 3 A/B variants, save the best ad, and show the Results page."""
    form_data = {
        "product_name": request.form.get("product_name", "").strip(),
        "category": request.form.get("category", "").strip(),
        "main_benefit": request.form.get("main_benefit", "").strip(),
        "target_audience": request.form.get("target_audience", "").strip(),
        "problem_solved": request.form.get("problem_solved", "").strip(),
        "features": request.form.get("features", "").strip(),
        "keywords": request.form.get("keywords", "").strip(),
        "offer": request.form.get("offer", "").strip(),
        "platform": request.form.get("platform", "Google Ads").strip(),
        "tone": request.form.get("tone", "Professional").strip(),
    }

    required_fields = [
        ("product_name", "Product or Service Name"),
        ("category", "Product Category"),
        ("main_benefit", "Main Benefit"),
        ("target_audience", "Target Audience"),
        ("problem_solved", "Problem Solved"),
        ("features", "Important Features"),
    ]
    missing = [label for key, label in required_fields if not form_data[key]]
    if missing:
        flash(f"Please fill in required fields: {', '.join(missing)}", "error")
        return redirect(url_for("create_ad"))

    try:
        variants = generate_ab_variants(form_data)
    except ValueError as err:
        flash(str(err), "error")
        return redirect(url_for("create_ad"))

    best_variant = next((v for v in variants if v["is_best"]), variants[0])
    save_ad_record(form_data["product_name"], best_variant)

    # Store latest generation in session for A/B Testing Studio view
    session["latest_form"] = form_data
    session["latest_variants"] = variants

    return render_template(
        "results.html",
        form_data=form_data,
        variants=variants,
        best_variant=best_variant,
    )


@app.route("/ab-testing", methods=["GET"])
def ab_testing():
    """Render the dedicated A/B Testing Studio."""
    variants = session.get("latest_variants")
    form_data = session.get("latest_form")
    return render_template(
        "ab_testing.html",
        variants=variants,
        form_data=form_data,
    )


@app.route("/my-ads", methods=["GET"])
def my_ads():
    """Render saved advertisements with search and platform filtering."""
    query = request.args.get("q", "").strip()
    platform_filter = request.args.get("platform", "").strip()
    ads = search_ads(query=query, platform_filter=platform_filter)
    platforms = get_supported_platforms()
    return render_template(
        "my_ads.html",
        ads=ads,
        platforms=platforms,
        query=query,
        platform_filter=platform_filter,
    )


@app.route("/delete-ad/<int:ad_id>", methods=["POST"])
def delete_ad_route(ad_id):
    """Delete a saved advertisement and redirect back."""
    if delete_ad(ad_id):
        flash("Advertisement deleted.", "success")
    else:
        flash("Advertisement not found.", "error")
    return redirect(request.referrer or url_for("my_ads"))


@app.route("/analytics", methods=["GET"])
def analytics():
    """Render the Analytics page with Chart.js visualizations."""
    summary = get_analytics_summary()
    return render_template("analytics.html", summary=summary)


@app.route("/templates", methods=["GET"])
def templates_page():
    """Render the Advertisement Templates library."""
    templates_list = _load_preset_templates()
    return render_template("templates.html", templates_list=templates_list)


@app.route("/download-txt", methods=["POST"])
def download_txt():
    """Download an advertisement as a clean .txt file."""
    headline = request.form.get("headline", "")
    description = request.form.get("description", "")
    cta = request.form.get("cta", "")
    platform = request.form.get("platform", "Ad")
    score = request.form.get("score", "")

    content = (
        f"AdCraft AI - Generated Advertisement ({platform})\n"
        f"{'=' * 50}\n"
        f"Headline: {headline}\n"
        f"Description: {description}\n"
        f"Call To Action: {cta}\n"
        f"Estimated CTR Score: {score}/100 (Rule-based attractiveness score)\n"
    )
    return Response(
        content,
        mimetype="text/plain",
        headers={"Content-Disposition": "attachment;filename=adcraft_copy.txt"},
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5001)
