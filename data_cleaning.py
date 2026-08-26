import re


def clean_text(text):
    """
    Clean individual text
    """

    text = str(text).lower()

    
    text = re.sub(r"http\S+|www\S+", "", text)

    
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    
    text = re.sub(r"\s+", " ", text).strip()

    return text


def clean_data(data):
    """
    Input:
    [
        {"text": "..."}
    ]

    Output:
    [
        {"text": "...cleaned..."}
    ]
    """

    cleaned_output = []

    for item in data:

        cleaned_text = clean_text(item["text"])

        if cleaned_text:

            cleaned_output.append({
                "text": cleaned_text
            })

    return cleaned_output
