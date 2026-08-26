import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from data_collection import collect_data
from data_cleaning import clean_data
from sentiment_engine import get_sentiment
from insight_engine import generate_insights
from report_generator import generate_report


# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------

st.set_page_config(
    page_title="Brand Perception Intelligence System",
    layout="wide"
)


# -------------------------------------------------
# TITLE
# -------------------------------------------------

st.title("Brand Perception Intelligence System")

st.write(
    "Upload a CSV file to analyze customer sentiment and brand perception insights."
)


# -------------------------------------------------
# FILE UPLOAD
# -------------------------------------------------


uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

language = st.selectbox(
    "Select Report Language",
    ["English", "Kannada", "Hindi"]
)



# -------------------------------------------------
# RUN PIPELINE
# -------------------------------------------------

if uploaded_file:

    st.success("CSV File Uploaded Successfully")

    # ---------------------------------------------
    # DATA COLLECTION
    # ---------------------------------------------

    raw_data = collect_data(uploaded_file)

    # ---------------------------------------------
    # DATA CLEANING
    # ---------------------------------------------

    cleaned_data = clean_data(raw_data)

    # ---------------------------------------------
    # SENTIMENT ANALYSIS
    # ---------------------------------------------

    with st.spinner("Running Sentiment Analysis..."):
        sentiment_output = get_sentiment(cleaned_data)

    # ---------------------------------------------
    # INSIGHT ENGINE
    # ---------------------------------------------

    insights = generate_insights(sentiment_output)

    # ---------------------------------------------
    # REPORT GENERATION
    # ---------------------------------------------

    report = generate_report(insights, language)

    # =================================================
    # MAIN OUTPUT SECTION
    # =================================================

    st.header("Final Brand Perception Report")

    st.text(report)

    # ---------------------------------------------
    # DOWNLOAD REPORT BUTTON
    # ---------------------------------------------

    st.download_button(
        label="Download Report",
        data=report,
        file_name="brand_perception_report.txt",
        mime="text/plain"
    )

    # =================================================
    # METRICS SECTION
    # =================================================

    active_aspects = {
        aspect: data
        for aspect, data in insights.items()
        if data["mentions"] > 0
    }

    if active_aspects:

        strongest_aspect = max(
            active_aspects.items(),
            key=lambda x: x[1]["avg_score"]
        )[0]

        most_discussed = max(
            active_aspects.items(),
            key=lambda x: x[1]["mentions"]
        )[0]

        total_reviews = len(cleaned_data)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Reviews",
            total_reviews
        )

        col2.metric(
            "Strongest Aspect",
            strongest_aspect.replace("_", " ").title()
        )

        col3.metric(
            "Most Discussed Aspect",
            most_discussed.replace("_", " ").title()
        )

    # =================================================
    # CHART 1 — MENTION ANALYSIS
    # =================================================

    st.header("Aspect Mention Analysis")

    mention_data = {
        aspect: data["mentions"]
        for aspect, data in insights.items()
    }

    mention_df = pd.DataFrame(
        list(mention_data.items()),
        columns=["Aspect", "Mentions"]
    )

    fig1, ax1 = plt.subplots()

    ax1.bar(
        mention_df["Aspect"],
        mention_df["Mentions"]
    )

    ax1.set_xlabel("Brand Aspects")
    ax1.set_ylabel("Number of Mentions")
    ax1.set_title("Aspect Mention Frequency")

    plt.xticks(rotation=45)

    st.pyplot(fig1)

    # =================================================
    # CHART 2 — AVG SENTIMENT SCORE
    # =================================================

    st.header("Average Sentiment Score")

    score_data = {
        aspect: data["avg_score"]
        for aspect, data in insights.items()
    }

    score_df = pd.DataFrame(
        list(score_data.items()),
        columns=["Aspect", "Average Score"]
    )

    fig2, ax2 = plt.subplots()

    ax2.bar(
        score_df["Aspect"],
        score_df["Average Score"]
    )

    ax2.set_xlabel("Brand Aspects")
    ax2.set_ylabel("Average Sentiment Score")
    ax2.set_title("Average Sentiment by Aspect")

    plt.xticks(rotation=45)

    st.pyplot(fig2)

    # =================================================
    # PIE CHART — SENTIMENT DISTRIBUTION
    # =================================================

    st.header("Sentiment Distribution")

    positive_count = 0
    negative_count = 0
    neutral_count = 0

    for item in sentiment_output:

        if item["sentiment"] == "positive":
            positive_count += 1

        elif item["sentiment"] == "negative":
            negative_count += 1

        else:
            neutral_count += 1

    pie_labels = [
        "Positive",
        "Negative",
        "Neutral"
    ]

    pie_sizes = [
        positive_count,
        negative_count,
        neutral_count
    ]

    fig3, ax3 = plt.subplots()

    ax3.pie(
        pie_sizes,
        labels=pie_labels,
        autopct="%1.1f%%"
    )

    ax3.set_title("Overall Sentiment Distribution")

    st.pyplot(fig3)

    # =================================================
    # EXPANDABLE TECHNICAL OUTPUT
    # =================================================

    with st.expander("View Technical Pipeline Output"):

        st.subheader("Raw Data")
        st.write(raw_data[:40])

        st.subheader("Cleaned Data")
        st.write(cleaned_data[:40])

        st.subheader("Sentiment Output")
        st.write(sentiment_output[:40])

        st.subheader("Aspect Insights")
        st.write(insights)
