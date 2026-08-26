
# insight_engine.py

from keyword_extractor import extract_keywords

# ------------------------------------------------
# ASPECT CONFIGURATION
# ------------------------------------------------

ASPECTS = {

    "pricing": [
        "price",
        "pricing",
        "cost",
        "expensive",
        "cheap",
        "overpriced",
        "affordable",
        "worth",
        "value"
    ],

    "design": [
        "design",
        "style",
        "look",
        "aesthetic",
        "outfit",
        "collection",
        "stylish",
        "colorway",
        "shoe",
        "shoes",
        "trainers",
        "fashion"
    ],

    "quality": [
        "quality",
        "material",
        "fabric",
        "durability",
        "finish",
        "premium",
        "build"
    ],

    "comfort": [
        "comfort",
        "comfortable",
        "comfortably",
        "fit",
        "tight",
        "loose",
        "comfy",
        "wear",
        "feet",
        "soft"
    ],

    "brand_image": [
        "brand",
        "luxury",
        "iconic",
        "status",
        "prestige",
        "reputation"
    ],

    "trend": [
        "trend",
        "trending",
        "viral",
        "hype",
        "runway",
        "fashion"
    ],

    "celebrity": [
        "celebrity",
        "ambassador",
        "influencer",
        "jisoo",
        "lisa"
    ],

    "availability": [
        "availability",
        "stock",
        "limited",
        "sold",
        "exclusive"
    ]
}

# ------------------------------------------------
# CONTEXT WORDS
# ------------------------------------------------

INTENSIFIERS = {

    "very": 1.5,
    "extremely": 2.0,
    "too": 1.7,
    "so": 1.3,
    "really": 1.4,
    "super": 1.6
}

NEGATIONS = [
    "not",
    "no",
    "never",
    "n't"
]

# ------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------

def get_intensity(text):

    score = 1.0

    for word, value in INTENSIFIERS.items():

        if word in text:

            score *= value

    return score


def has_negation(text):

    return any(
        word in text
        for word in NEGATIONS
    )


def match_aspect(word):

    word = word.lower()

    for aspect, keywords in ASPECTS.items():

        for keyword in keywords:

            # partial phrase matching
            if keyword in word:

                return aspect

    return None

# ------------------------------------------------
# MAIN INSIGHT ENGINE
# ------------------------------------------------

def generate_insights(sentiment_results):

    insights = {

        aspect: {
            "score": 0.0,
            "mentions": 0
        }

        for aspect in ASPECTS
    }

    # --------------------------------------------
    # PROCESS EACH REVIEW
    # --------------------------------------------

    for item in sentiment_results:

        text = item["text"].lower()

        sentiment = item["sentiment"]

        confidence = item.get("score", 100) / 100

        # ----------------------------------------
        # BASE SENTIMENT SCORE
        # ----------------------------------------

        if sentiment == "positive":

            base = 1

        elif sentiment == "negative":

            base = -1

        else:

            base = 0

        # ----------------------------------------
        # NEGATION HANDLING
        # ----------------------------------------

        if has_negation(text) and base != 0:

            base *= -1

        # ----------------------------------------
        # HANDLE "BUT" CLAUSES
        # ----------------------------------------

        if "but" in text:

            parts = text.split("but")

        else:

            parts = [text]

        # ----------------------------------------
        # PROCESS EACH TEXT PART
        # ----------------------------------------

        for i, part in enumerate(parts):

            intensity = get_intensity(part)

            # second clause stronger
            if i == 1:

                intensity *= 1.5

            final_score = (

                base *
                intensity *
                confidence
            )

            # ------------------------------------
            # KEYBERT EXTRACTION
            # ------------------------------------

            words = extract_keywords(part)

            # debug print
            print("Extracted Keywords:", words)

            # ------------------------------------
            # MATCH ASPECTS
            # ------------------------------------

            matched_aspects = set()

            for word in words:

                aspect = match_aspect(word)

                if aspect:

                    # prevent duplicate counting
                    if aspect not in matched_aspects:

                        insights[aspect]["score"] += final_score

                        insights[aspect]["mentions"] += 1

                        matched_aspects.add(aspect)

    # --------------------------------------------
    # NORMALIZATION
    # --------------------------------------------

    for aspect in insights:

        mentions = insights[aspect]["mentions"]

        if mentions > 0:

            insights[aspect]["avg_score"] = round(

                insights[aspect]["score"] / mentions,

                2
            )

        else:

            insights[aspect]["avg_score"] = 0.0

    # --------------------------------------------
    # RETURN FINAL INSIGHTS
    # --------------------------------------------

    return insights
