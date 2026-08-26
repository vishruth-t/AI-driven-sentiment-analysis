# report_generator.py

from deep_translator import GoogleTranslator


def classify_sentiment(avg_score):
    """
    Convert numerical score into sentiment label
    """

    if avg_score >= 0.7:
        return "strongly positive"

    elif avg_score >= 0.2:
        return "positive"

    elif avg_score <= -0.7:
        return "strongly negative"

    elif avg_score <= -0.2:
        return "negative"

    else:
        return "mixed"


def generate_report(insights, language="English"):
    """
    Input:
    {
      "aspect": {
          "score": float,
          "mentions": int,
          "avg_score": float
      }
    }

    Output:
    Human-readable report
    """

    report_lines = []

    # -----------------------------------
    # REMOVE UNUSED ASPECTS
    # -----------------------------------

    active_aspects = {
        aspect: data
        for aspect, data in insights.items()
        if data["mentions"] > 0
    }

    # -----------------------------------
    # HANDLE EMPTY CASE
    # -----------------------------------

    if not active_aspects:
        final_report = "No significant brand insights were detected."

        if language != "English":

            language_map = {
                "Kannada": "kn",
                "Hindi": "hi"
            }

            final_report = GoogleTranslator(
                source="auto",
                target=language_map[language]
            ).translate(final_report)

        return final_report

    # -----------------------------------
    # GENERATE ASPECT INSIGHTS
    # -----------------------------------

    for aspect, data in active_aspects.items():

        avg_score = data["avg_score"]
        mentions = data["mentions"]

        sentiment_label = classify_sentiment(avg_score)

        sentence = (
            f"{aspect.replace('_', ' ').title()} "
            f"received {sentiment_label} feedback "
            f"with {mentions} mentions."
        )

        report_lines.append(sentence)

    # -----------------------------------
    # RANKING SECTION
    # -----------------------------------

    ranked_aspects = sorted(
        active_aspects.items(),
        key=lambda x: x[1]["avg_score"],
        reverse=True
    )

    strongest_aspect = ranked_aspects[0][0]

    report_lines.append("\nOverall Analysis:")

    report_lines.append(
        f"{strongest_aspect.replace('_', ' ').title()} "
        f"is the strongest-performing aspect."
    )

    # -----------------------------------
    # NEGATIVE ASPECT ANALYSIS
    # -----------------------------------

    negative_aspects = {
        aspect: data
        for aspect, data in active_aspects.items()
        if data["avg_score"] < 0
    }

    if negative_aspects:

        weakest_aspect = min(
            negative_aspects.items(),
            key=lambda x: x[1]["avg_score"]
        )[0]

        report_lines.append(
            f"{weakest_aspect.replace('_', ' ').title()} "
            f"shows the most negative perception."
        )

    # -----------------------------------
    # MOST DISCUSSED ASPECT
    # -----------------------------------

    most_discussed = max(
        active_aspects.items(),
        key=lambda x: x[1]["mentions"]
    )[0]

    report_lines.append(
        f"{most_discussed.replace('_', ' ').title()} "
        f"was the most discussed aspect among users."
    )

    # -----------------------------------
    # FINAL REPORT
    # -----------------------------------

    final_report = "\n".join(report_lines)

    # -----------------------------------
    # TRANSLATION SECTION
    # -----------------------------------

    if language != "English":

        language_map = {
            "Kannada": "kn",
            "Hindi": "hi"
        }

        final_report = GoogleTranslator(
            source="auto",
            target=language_map[language]
        ).translate(final_report)

    return final_report
