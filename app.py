# app.py
import streamlit as st
import pandas as pd
from sentiment import analyze_sentiment
from config import CSV_PATH
import os

st.set_page_config(page_title="YouTube Sentiment App", layout="wide")
st.title("🎥 YouTube Comments Sentiment Analyzer")
st.markdown("Analyze sentiment of YouTube comments using NLP, emojis, and rules.")

# Load sample data
@st.cache_data
def load_sample_data():
    if os.path.exists(CSV_PATH):
        return pd.read_csv(CSV_PATH)
    else:
        st.error("Sample data not found!")
        return pd.DataFrame()

# Sidebar
with st.sidebar:
    st.header("Options")
    mode = st.radio("Choose Mode", ["Single Comment", "Batch Analysis", "Sample Dataset"])
    st.markdown("---")
    st.info("Model: TextBlob + spaCy + Emoji + Rules")

# Main App
if mode == "Single Comment":
    st.subheader("Analyze One Comment")
    user_input = st.text_area("Enter YouTube comment:", height=100)
    if st.button("Analyze Sentiment"):
        if user_input.strip():
            with st.spinner("Analyzing..."):
                result = analyze_sentiment(user_input)
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Sentiment", result["label"])
                st.metric("Score", result["final_score"])
            with col2:
                st.write("**Original:**", result["original"])
                st.write("**Cleaned:**", result["cleaned"])
                st.write("**Emojis:**", " ".join(result["emojis"]) if result["emojis"] else "None")
            st.json(result, expanded=False)
        else:
            st.warning("Please enter a comment.")

elif mode == "Batch Analysis":
    st.subheader("Batch Comment Analysis")
    comments_input = st.text_area("Enter comments (one per line):", height=200)
    if st.button("Analyze All"):
        if comments_input.strip():
            comments = [c.strip() for c in comments_input.split("\n") if c.strip()]
            results = []
            for c in comments:
                res = analyze_sentiment(c)
                results.append({
                    "Comment": res["original"],
                    "Sentiment": res["label"],
                    "Score": res["final_score"]
                })
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)
            
            # Summary
            summary = df["Sentiment"].value_counts()
            col1, col2, col3 = st.columns(3)
            col1.metric("Positive", summary.get("Positive", 0))
            col2.metric("Negative", summary.get("Negative", 0))
            col3.metric("Neutral", summary.get("Neutral", 0))
            
            csv = df.to_csv(index=False).encode()
            st.download_button("Download Results", csv, "sentiment_results.csv", "text/csv")
        else:
            st.warning("Enter at least one comment.")

elif mode == "Sample Dataset":
    st.subheader("Analyze Sample YouTube Comments")
    df = load_sample_data()
    if not df.empty:
        if st.button("Run Analysis on Sample Data"):
            with st.spinner("Analyzing 20 sample comments..."):
                results = []
                for comment in df["comment"]:
                    res = analyze_sentiment(comment)
                    results.append({
                        "Comment": res["original"],
                        "Sentiment": res["label"],
                        "Score": res["final_score"]
                    })
                result_df = pd.DataFrame(results)
                st.dataframe(result_df, use_container_width=True)
                
                # Charts
                col1, col2 = st.columns(2)
                with col1:
                    st.bar_chart(result_df["Sentiment"].value_counts())
                with col2:
                    st.line_chart(result_df["Score"])
                
                csv = result_df.to_csv(index=False).encode()
                st.download_button("Download Sample Results", csv, "sample_sentiment.csv", "text/csv")
    else:
        st.error("Sample file missing!")

st.markdown("---")
st.caption("Built with ❤️ using Streamlit, spaCy, TextBlob & Emoji Analysis")