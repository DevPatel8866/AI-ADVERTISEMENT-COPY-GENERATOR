# AI Advertisement Copy Generator

**Internship Task ID:** AI-CM-004  
**Company:** Data Alcott Systems  

## 1. Project Overview
The **AI Advertisement Copy Generator** is a Python and Flask web application that automatically generates platform-specific advertisement copy—including headlines, descriptions, Calls To Action (CTAs), and A/B testing variants—using Natural Language Processing (NLTK), rule-based optimization, and JSON-based analytics.

## 2. Problem Statement
Digital marketers, small businesses, and students often struggle to write engaging, platform-compliant advertisement copy across multiple channels. Each advertising platform has different character limits, writing tones, and structural requirements. Manually crafting and comparing multiple variations is time-consuming and error-prone.

## 3. Project Objectives
- Automate advertisement copywriting for five major digital advertising platforms.
- Enforce configurable platform character limits with intelligent word-boundary truncation.
- Integrate user-provided keywords naturally using NLTK text preprocessing.
- Analyse emotional triggers and marketing power words in generated copy.
- Provide a transparent, rule-based estimated content attractiveness (CTR) score and three A/B testing variants.
- Track generation statistics using Pandas and local JSON storage without requiring a database or paid APIs.

## 4. Features and Functionalities
- **Multi-Platform Support:** Dedicated configurations and live previews for 5 platforms.
- **Headline & Body Copy Generation:** Multiple template categories (Benefit, Action, Question, Urgency, Social Proof, Professional; Problem-Solution, Feature-Benefit, Statistics-Based, Offer-Based, General Promotional).
- **CTA Library:** 9 curated CTAs matched to product category.
- **Smart Character Optimization:** Word-boundary truncation ensuring generated copy never exceeds configured limits.
- **NLP Keyword Integration, Emotional Triggers & Power Words:** Detects 6 emotional trigger categories (Fear, Trust, Curiosity, Urgency, Belonging, Savings and benefits) and marketing power words.
- **Rule-Based Estimated CTR Scoring:** Scores ads from 0–100 with a clear score breakdown.
- **A/B Testing Studio:** Generates Variant A, Variant B, and Variant C and highlights the highest-scoring variant.
- **Dashboard & Analytics:** Interactive Chart.js visualizations and Pandas-powered statistics.
- **Saved Advertisements & Templates:** Search/filter saved ads, download as `.txt`, and autofill from 6 curated campaign templates.

## 5. Supported Advertising Platforms
- **Google Ads** (Initial configurable limits: 30-char headline, 90-char description)
- **Facebook Ads** (Initial configurable limits: 40-char headline, 125-char description)
- **Instagram Ads** (Initial configurable limits: 40-char headline, 125-char description)
- **LinkedIn Ads** (Initial configurable limits: 70-char headline, 100-char description)
- **Display Ads** (Initial configurable limits: 30-char headline, 90-char description)

*(Note: These limits are configurable in `platform_config.py` and are not presented as verified current official platform specifications.)*

## 6. Technologies Used
- **Backend:** Python 3, Flask
- **NLP & Data:** NLTK, Pandas
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js, Font Awesome
- **Storage:** JSON (`data/generated_ads.json`, `data/ad_templates.json`)
- **Version Control:** Git

## 7. Project Folder Structure
```text
AI ADVERTISEMENT COPY GENERATOR/
├── app.py
├── generator.py
├── platform_config.py
├── templates.py
├── nlp_processor.py
├── optimizer.py
├── analytics.py
├── storage.py
├── requirements.txt
├── .gitignore
├── README.md
├── SUBMISSION_CHECKLIST.md
├── VIDEO_SCRIPT.md
├── BLOG_POST_DRAFT.md
├── PROJECT_REPORT.pdf
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   ├── create_ad.html
│   ├── results.html
│   ├── ab_testing.html
│   ├── analytics.html
│   ├── my_ads.html
│   └── templates.html
├── static/
│   ├── css/style.css
│   ├── js/script.js
│   └── images/logo.png
├── data/
│   ├── ad_templates.json
│   └── generated_ads.json
└── screenshots/
```

## 8. Installation Requirements
- macOS (or Linux/Windows)
- Python 3.9+
- `pip` and `venv`

## 9. Step-by-Step Installation Instructions

### macOS
1. Open Terminal and navigate to the project directory:
   ```bash
   cd "AI ADVERTISEMENT COPY GENERATOR"
   ```
2. Create and activate the virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Windows
1. Open Command Prompt (`cmd`) inside the project directory.
2. Create and activate the virtual environment:
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```

## 10. How to Run the Application Locally

- **macOS:**
  ```bash
  source venv/bin/activate && python3 app.py
  ```
- **Windows:**
  ```cmd
  venv\Scripts\activate && python app.py
  ```

Open your browser and visit: `http://127.0.0.1:5001`

## 11. How to Use the Application
1. Explore the **Interactive Demo** on the Landing Page (`/`) or click **Start Creating**.
2. In the **Creation Studio** (`/create`), select a platform, enter product details (or click a Quick Fill Demo button), and click **Generate Advertisement & A/B Variants**.
3. Review the **Results** (`/generate`), copy or download the ad as `.txt`, or compare variants in **A/B Testing** (`/ab-testing`).
4. View saved ads in **My Advertisements** (`/my-ads`) and charts in **Analytics** (`/analytics`).

## 12. Explanation of Advertisement Generation, A/B Testing & Estimated CTR Scoring
- **Advertisement Generation:** `generator.py` combines user inputs with structured templates in `templates.py` and integrates keywords via `nlp_processor.py` without inventing fake testimonials or statistics.
- **A/B Testing:** `optimizer.py` generates three distinct variations (Variant A: Benefit-focused, Variant B: Question/Feature-focused, Variant C: Urgency/Promotional-focused) and highlights the highest-scoring one.
- **Estimated CTR Scoring:** A transparent, rule-based content attractiveness score (0–100) evaluating power words, emotional triggers, numbers, questions, keyword relevance, and length balance. It is not a machine learning model trained on live campaign data.

## 13. Screenshots
Screenshots of the running application are stored in the `screenshots/` directory.

## 14. Limitations and Future Enhancements
- **Limitations:** Uses rule-based templates and heuristic scoring rather than live ad-network performance data.
- **Future Enhancements:** CSV/PDF export of A/B variants, optional open-source LLM paraphrasing, and multi-language support.

## 15. Internship Task Information
- **Task ID:** AI-CM-004
- **Organization:** Data Alcott Systems
