"""
nlp_processor.py
----------------
Handles Natural Language Processing (NLP) tasks using NLTK:
- Text preprocessing and tokenization
- Keyword extraction and natural keyword integration
- Emotional trigger detection
- Marketing power-word detection
"""

import re
from collections import Counter
import nltk

# Built-in fallback stopwords in case NLTK stopwords corpus is not downloaded
FALLBACK_STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will", "would",
    "could", "should", "may", "might", "must", "can", "it", "its", "this",
    "that", "these", "those", "you", "your", "we", "our", "they", "their",
    "as", "if", "so", "than", "too", "very", "just", "about", "into", "over",
}

EMOTIONAL_TRIGGERS = {
    "Fear": [
        "miss", "struggling", "risk", "problem", "tired", "avoid", "mistake",
        "falling behind", "lose", "worry", "stuck",
    ],
    "Trust": [
        "trusted", "reliable", "proven", "backed", "designed", "built",
        "professional", "quality", "verified", "authentic",
    ],
    "Curiosity": [
        "discover", "unlock", "secret", "why", "how", "ready", "want",
        "explore", "learn", "see",
    ],
    "Urgency": [
        "now", "today", "limited", "fast", "don't miss", "hurry", "act",
        "instant", "immediately", "soon",
    ],
    "Belonging": [
        "community", "team", "join", "together", "students", "professionals",
        "creators", "members", "choose",
    ],
    "Savings and benefits": [
        "free", "save", "discount", "offer", "deal", "benefit", "value",
        "bonus", "affordable", "results",
    ],
}

POWER_WORDS = [
    "free", "new", "proven", "exclusive", "premium",
    "powerful", "essential", "effortless", "special", "limited",
    "smart", "fast", "simple", "reliable", "unlock", "discover",
]


def _get_stopwords():
    """Return NLTK English stopwords if available, otherwise fallback set."""
    try:
        from nltk.corpus import stopwords
        return set(stopwords.words("english"))
    except LookupError:
        return FALLBACK_STOPWORDS


def tokenize_text(text):
    """Tokenize text using NLTK word_tokenize with a regex fallback."""
    if not text:
        return []
    try:
        return nltk.word_tokenize(text)
    except LookupError:
        return re.findall(r"[A-Za-z0-9']+", text)


def preprocess_text(text):
    """Lowercase, tokenize, and remove punctuation and stopwords."""
    if not text:
        return []
    stop_words = _get_stopwords()
    tokens = tokenize_text(text.lower())
    cleaned = [
        re.sub(r"[^a-z0-9]", "", token)
        for token in tokens
    ]
    return [t for t in cleaned if t and len(t) > 1 and t not in stop_words]


def extract_keywords(text, top_n=5):
    """Extract the top_n most frequent meaningful words from text."""
    tokens = preprocess_text(text)
    if not tokens:
        return []
    counts = Counter(tokens)
    return [word for word, _ in counts.most_common(top_n)]


def parse_user_keywords(keywords_input):
    """Parse comma-separated keywords entered by the user into a clean list."""
    if not keywords_input:
        return []
    raw = [kw.strip() for kw in keywords_input.split(",")]
    seen = set()
    unique = []
    for kw in raw:
        if kw and kw.lower() not in seen:
            seen.add(kw.lower())
            unique.append(kw)
    return unique


def integrate_keywords(text, keywords, max_keywords=2):
    """
    Naturally integrate missing user keywords into the text without
    unnecessary repetition.
    """
    if not text or not keywords:
        return text, []

    text_lower = text.lower()
    used_keywords = [kw for kw in keywords if kw.lower() in text_lower]
    missing_keywords = [kw for kw in keywords if kw.lower() not in text_lower]

    added = [kw for kw in missing_keywords[:max_keywords]]
    updated_text = text
    if added:
        joined = ", ".join(added)
        if updated_text.endswith("."):
            updated_text = f"{updated_text[:-1]} ({joined})."
        else:
            updated_text = f"{updated_text} ({joined})"

    all_used = used_keywords + added
    return updated_text, all_used


def detect_emotional_triggers(text):
    """
    Analyse text and return a dictionary of detected emotional triggers
    mapped to the matched trigger words.
    """
    if not text:
        return {}
    text_lower = text.lower()
    detected = {}
    for category, words in EMOTIONAL_TRIGGERS.items():
        matches = [w for w in words if re.search(rf"\b{re.escape(w)}\b", text_lower)]
        if matches:
            detected[category] = matches
    return detected


def detect_power_words(text):
    """Return a list of marketing power words found in the text."""
    if not text:
        return []
    text_lower = text.lower()
    found = [
        pw for pw in POWER_WORDS
        if re.search(rf"\b{re.escape(pw)}\b", text_lower)
    ]
    return found
