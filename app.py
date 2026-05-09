import streamlit as st
from transformers import pipeline

# Page Config
st.set_page_config(
    page_title="AI Sentiment Analyzer",
    page_icon="🧠",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1 {
    color: white;
    text-align: center;
}

.stMarkdown {
    color: white;
}

.input-text {
    text-align: center;
    color: #AAAAAA;
    font-size: 18px;
    margin-bottom: 20px;
}

.result-card {
    background-color: #161B22;
    padding: 20px;
    border-radius: 12px;
    margin-top: 20px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# Load Model
classifier = pipeline("sentiment-analysis")

# Title
st.title("🧠 AI Sentiment Analyzer")

st.markdown(
    "<p class='input-text'>Enter a sentence and let AI analyze the sentiment</p>",
    unsafe_allow_html=True
)

# Text Input
text = st.text_area(
    "Enter your text here",
    height=150
)

# Analyze Button
if st.button("Analyze Sentiment"):

    if text.strip() != "":

        with st.spinner("Analyzing..."):

            result = classifier(text)

            label = result[0]["label"]
            score = result[0]["score"]

        st.subheader("Analysis Result")

        st.markdown(
            f"""
            <div class="result-card">
                <h2>{label}</h2>
                <h3>Confidence: {score:.2%}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter some text.")