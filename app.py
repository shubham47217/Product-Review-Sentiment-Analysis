
import streamlit as st
import joblib

st.set_page_config(
    page_title="Product Review Sentiment Analysis",
    page_icon="⭐",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load("sentiment_model.pkl")

model = load_model()

st.title("Product Review Sentiment Analysis")

st.write(
    "Enter a customer product review below "
    "to predict whether the sentiment is positive or negative."
)

review = st.text_area("Enter your product review:")

if st.button("Analyze Sentiment"):

    if review.strip():

        prediction = model.predict([review])[0]

        if prediction == 1:
            st.success("Positive Review 😊")
        else:
            st.error("Negative Review ☹️")

    else:
        st.warning("Please enter a review first.")

st.divider()

st.caption("Developed using Python, NLP and Machine Learning.")
