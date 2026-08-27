# AI-driven Customer Feedback and Sentiment Analysis 
----

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.20%2B-red.svg)](https://streamlit.io/)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-yellow.svg)](https://huggingface.co/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An end-to-end, multi-module sentiment and aspect-based analytical pipeline designed to convert massive volumes of unstructured customer feedback, social media comments, and web data into actionable business intelligence.

Powered by HuggingFace's RoBERTa transformer model (`cardiffnlp/twitter-roberta-base-sentiment`), customized **Aspect-Based Sentiment Analysis (ABSA)**, **Intensity-Weighted Scoring**, and an interactive **Streamlit Dashboard**, this system empowers emerging brands and enterprises to assess product strengths, pinpoint weaknesses, and track brand perception at zero recurring cost.

---

## 📌 Table of Contents
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Seven-Module Pipeline](#-seven-module-pipeline)
- [Mathematical & Analytical Framework](#-mathematical--analytical-framework)
- [Aspect Mapping & Intensity Weighting](#-aspect-mapping--intensity-weighting)
- [Installation & Setup](#-installation--setup)
- [Usage Guide](#-usage-guide)
- [Dashboard Preview & Metrics](#-dashboard-preview--metrics)
- [Authors & Acknowledgments](#-authors--acknowledgments)
- [Citation](#-citation)

---

## ✨ Key Features

- 🧠 **RoBERTa Transformer Sentiment Engine:** Utilizes the `cardiffnlp/twitter-roberta-base-sentiment` model (fine-tuned on 58+ million tweets) for robust 3-class sentiment classification (Positive, Neutral, Negative) with confidence scoring.
- 🎯 **Aspect-Based Sentiment Analysis (ABSA):** Automatically categorizes customer commentary across key brand dimensions: *Pricing, Design, Quality, Comfort, Sustainability, Brand Image, Availability, Trends, and Celebrity/Influencer Collaborations*.
- ⚡ **Intensity-Weighted Insight Engine:** Applies multiplicative weighting factors to emotional amplifiers (e.g., *"extremely"*, *"absolutely"*, *"outrageously"*) to distinguish mild feedback from high-impact user sentiment.
- 📊 **Brand Perception Score (0–100):** Calculates an aggregated index indicating overall public sentiment balance.
- 📝 **Automated Executive Summaries:** Generates non-technical plain English reports highlighting key product strengths, vulnerabilities, and actionable takeaways for business stakeholders.
- 🌐 **Dual-Mode Interactive Dashboard:**
  - **Dataset Analysis Tab:** Supports single-text evaluation and batch CSV file processing.
  - **Live Real-Time Analysis Tab:** Fetches and analyzes live streaming data from Reddit and news web APIs for real-time brand monitoring.
- 🗄️ **Persistent SQLite Storage:** Automatically logs processed texts, metadata, scores, and timestamps for historical tracking and trend analysis.

---

## 🏗 System Architecture

The processing pipeline takes raw, noisy user text from CSVs or Web APIs and transforms it into structured visualizations and executive reports through seven distinct stages.
+--------------------------------------------------------------------------+
|                                USER INPUT                                |
|      (Bulk CSV Upload / Single Text Entry / Live Reddit & News API)      |
+--------------------------------------------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                           1 & 2. DATA CLEANING                           |
|    (Removes URLs, Handles, Hashtags, Special Symbols & Lowercases)      |
+--------------------------------------------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                      3. SENTIMENT ENGINE (RoBERTa)                       |
|   (Classifies Positive/Neutral/Negative & Generates Confidence Scores)  |
+--------------------------------------------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                    4 & 5. INSIGHT ENGINE & ASPECT MAPPING               |
|   (Aspect Keyword Lookup + Intensity Multipliers [1.5x] + Aggregation)  |
+--------------------------------------------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                           6. REPORT GENERATOR                            |
|  (Computes Brand Perception Score & Identifies Strengths & Weaknesses)  |
+--------------------------------------------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                          7. STREAMLIT DASHBOARD                          |
| (Displays Pie Charts, Aspect Bar Graphs, Perception Gauges & Trend Lines)|
+--------------------------------------------------------------------------+

---

## ⚙️ Seven-Module Pipeline

1. **Data Collection Module:** Pulls raw feedback from local CSV files, direct text input, or external APIs (Reddit comments and News feeds).
2. **Data Preprocessing Module:** Cleans raw text by stripping URLs, hyper-links, special symbols, punctuation, and converting text to uniform lowercase.
3. **Sentiment Engine Module:** Passes cleaned text through HuggingFace's `cardiffnlp/twitter-roberta-base-sentiment` pipeline, returning probabilities for `Positive`, `Neutral`, and `Negative` classes. Results are stored in a local **SQLite database**.
4. **Insight Engine (Aspect Mapping & Weighting):** Maps extractable keywords to specific predefined brand categories and calculates sentiment contribution.
5. **Intensity Weighting Engine:** Scans text for intensity amplifiers (*"very"*, *"extremely"*, *"absolutely"*, *"too"*, *"highly"*, *"completely"*, *"incredibly"*). When detected, the sentiment contribution is scaled by a default factor of **1.5×**.
6. **Report Generator:** Synthesizes weighted aspect scores into a composite **Brand Perception Score** and produces high-level qualitative conclusions.
7. **Streamlit Interactive Dashboard:** Renders charts, distribution metrics, comparative aspect breakdowns, and provides downloadable evaluation reports.

---

## 📐 Mathematical & Analytical Framework

### Brand Perception Score Formula
The overall Brand Perception Score (scaled from 0 to 100) measures positive sentiment density adjusted for emotional intensity:

$$\text{Brand Perception Score} = \left( \frac{\text{Total Weighted Positive}}{\text{Total Weighted Positive} + \text{Total Weighted Negative}} \right) \times 100$$

- **Strength:** Identified as the aspect with the highest positive weighted ratio.
- **Weakness:** Identified as the aspect with the highest negative weighted ratio.

---

## 🏷️ Aspect Mapping & Intensity Weighting

### Aspect Taxonomy & Keyword Dictionary

| Aspect Category | Predefined Keyword Dictionary |
| :--- | :--- |
| **Pricing** | `price`, `cost`, `expensive`, `affordable`, `value`, `cheap`, `overpriced` |
| **Quality** | `quality`, `material`, `durable`, `finish`, `fabric`, `craftsmanship` |
| **Design** | `design`, `aesthetic`, `look`, `visual`, `style`, `collection`, `fit`, `zipper` |
| **Comfort** | `comfortable`, `comfort`, `cozy`, `soft`, `flattering`, `snug`, `feel` |
| **Sustainability** | `sustainable`, `eco`, `green`, `ethical`, `recycled` |
| **Celebrity** | `celebrity`, `collaboration`, `ambassador`, `influencer`, `endorsement` |
| **Brand Image** | `brand`, `reputation`, `trust`, `image`, `prestige` |
| **Availability** | `stock`, `sold out`, `availability`, `petite`, `size`, `shipping`, `store` |

---
