# sentiment_engine.py

from transformers import pipeline

# Load once
classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

def analyze_sentiment(text):
    result = classifier(text)[0]

    label = result["label"]
    confidence = round(result["score"] * 100, 1)

    if label == "LABEL_2":
        sentiment = "positive"
    elif label == "LABEL_0":
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return sentiment, confidence


def get_sentiment(data):
    """
    Input:
    [
      {"text": "..."}
    ]

    Output:
    [
      {"text": "...", "sentiment": "positive/negative/neutral", "score": float}
    ]
    """
    results = []

    for item in data:
        text = item["text"]
        sentiment, score = analyze_sentiment(text)

        results.append({
            "text": text,
            "sentiment": sentiment,
            "score": score
        })

    return results
