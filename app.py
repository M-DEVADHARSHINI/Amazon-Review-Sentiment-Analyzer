import streamlit as st
import pandas as pd
from data_loader import load_and_clean_data
from eda import plot_score_distribution, plot_review_length, generate_wordcloud
from sentiment_model import predict_sentiment
from keyword_extractor import extract_keywords

st.set_page_config(page_title="Amazon Review Sentiment Analyzer", layout="wide")
st.title("📦 Amazon Product Review Sentiment Analysis")

uploaded_file = st.file_uploader("Upload your Amazon Reviews CSV file", type=["csv"])
if uploaded_file is not None:
    df = load_and_clean_data(uploaded_file)
    st.subheader("📊 Exploratory Data Analysis")
    st.pyplot(plot_score_distribution(df))
    st.pyplot(plot_review_length(df))
    st.pyplot(generate_wordcloud(df))

    st.subheader("💬 Sentiment Prediction")
    review = st.text_area("Enter a review:")
    if st.button("Predict Sentiment"):
        sentiment = predict_sentiment(review)
        st.success(f"Predicted Sentiment: {sentiment}")

    st.subheader("🔑 Keyword Extraction")
    if st.button("Extract Keywords"):
        keywords = extract_keywords(" ".join(df['Cleaned_Text'].values))
        st.write("Top Keywords:", keywords)