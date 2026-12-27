"""
templates.py
------------
Contains reusable headline templates, body copy templates, and the CTA library
for generating platform-specific advertisements without inventing fake claims.
"""

HEADLINE_TEMPLATES = {
    "benefit": [
        "{product}: {benefit}",
        "Get {benefit} with {product}",
        "{benefit} Made Simple",
        "Unlock {benefit} Today",
    ],
    "action": [
        "Try {product} Now",
        "Start {benefit} Today",
        "Discover {product}",
        "Upgrade with {product}",
    ],
    "question": [
        "Need {benefit}?",
        "Ready for {benefit}?",
        "Struggling with {problem}?",
        "Want Better {category} Results?",
    ],
    "urgency": [
        "Don't Miss {product}",
        "Limited Time: {product}",
        "Act Now for {benefit}",
        "Start {product} Today",
    ],
    "social_proof": [
        "Trusted {category}: {product}",
        "Why {audience} Choose {product}",
        "Built for {audience}",
        "Popular {category} Choice",
    ],
    "professional": [
        "{product} for {audience}",
        "Elevate {category} with {product}",
        "Smart {category}: {product}",
        "Reliable {benefit} for {audience}",
    ],
}

BODY_TEMPLATES = {
    "problem_solution": [
        "Tired of {problem}? {product} helps {audience} achieve {benefit} with {features}.",
        "Solve {problem} fast. {product} is designed for {audience} seeking {benefit}.",
    ],
    "feature_benefit": [
        "{product} delivers {benefit} for {audience}. Key features: {features}.",
        "Designed for {audience}, {product} combines {features} to bring you {benefit}.",
    ],
    "statistics_based": [
        "Built for {audience} focused on {category} results. {product} offers {features} for {benefit}.",
        "Make every step count with {product}. Ideal for {audience} looking for {benefit} and {features}.",
    ],
    "offer_based": [
        "{offer} on {product}! Built for {audience} to enjoy {benefit} with {features}.",
        "Special offer: {offer}. Get {product} today and experience {benefit}.",
    ],
    "general_promotional": [
        "Discover {product} for {audience}. Experience {benefit} backed by {features}.",
        "Looking for {category} solutions? {product} brings {benefit} to {audience}.",
    ],
}

CTA_LIBRARY = [
    "Sign Up Now",
    "Get Started",
    "Start Free Trial",
    "Learn More",
    "Buy Now",
    "Contact Us",
    "Download Now",
    "Book a Demo",
    "Enroll Today",
]

# Maps product category keywords or tones to the most suitable CTAs
CATEGORY_CTA_MAP = {
    "course": ["Enroll Today", "Sign Up Now", "Learn More"],
    "education": ["Enroll Today", "Sign Up Now", "Learn More"],
    "training": ["Enroll Today", "Get Started", "Learn More"],
    "internship": ["Enroll Today", "Sign Up Now", "Learn More"],
    "software": ["Start Free Trial", "Book a Demo", "Get Started"],
    "saas": ["Start Free Trial", "Book a Demo", "Get Started"],
    "app": ["Download Now", "Start Free Trial", "Get Started"],
    "service": ["Contact Us", "Book a Demo", "Get Started"],
    "marketing": ["Contact Us", "Book a Demo", "Learn More"],
    "fitness": ["Get Started", "Sign Up Now", "Start Free Trial"],
    "skincare": ["Buy Now", "Learn More", "Get Started"],
    "ecommerce": ["Buy Now", "Learn More", "Get Started"],
    "product": ["Buy Now", "Get Started", "Learn More"],
}
