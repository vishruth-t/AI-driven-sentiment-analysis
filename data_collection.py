import pandas as pd


def collect_data(file_path):

    # -----------------------------
    # READ CSV
    # -----------------------------

    df = pd.read_csv(
        file_path,
        sep=None,
        engine="python"
    )

    # -----------------------------
    # NORMALIZE COLUMN NAMES
    # -----------------------------

    df.columns = [
        col.strip().lower()
        for col in df.columns
    ]

    # -----------------------------
    # POSSIBLE TEXT COLUMNS
    # -----------------------------

    possible_columns = [

        "review.text",
        "review",
        "reviews",
        "comment",
        "comments",
        "text",
        "review_title",
        "review title",
        "review content",
        "review_content",
        "content",
        "description",
        "body",
        "user review",
        "user_review",
        "reviewtext",
        "review text"
    ]

    text_column = None

    # -----------------------------
    # DETECT TEXT COLUMN
    # -----------------------------

    for col in possible_columns:

        if col in df.columns:

            text_column = col
            break

    # -----------------------------
    # ERROR HANDLING
    # -----------------------------

    if text_column is None:

        print("Available Columns:")
        print(df.columns)

        raise ValueError(
            "No valid text column found in CSV"
        )

    # -----------------------------
    # EXTRACT REVIEWS
    # -----------------------------

    output = []

    for text in df[text_column].dropna().head(1000):

        output.append({
            "text": str(text)
        })

    return output
