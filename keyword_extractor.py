from keybert import KeyBERT

# load KeyBERT model
kw_model = KeyBERT()


def extract_keywords(text):
    """
    Extract important keywords from text
    """

    keywords = kw_model.extract_keywords(
        text,
        keyphrase_ngram_range=(1, 2),
        stop_words='english',
        top_n=5
    )

    extracted_keywords = []

    for keyword in keywords:

        extracted_keywords.append(
            keyword[0]
        )

    return extracted_keywords
