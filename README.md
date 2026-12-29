
# Product Review Sentiment Analysis Using Machine Learning

## Project Overview
This project uses Natural Language Processing (NLP) and Machine Learning to analyze customer product reviews and classify them as Positive or Negative.

## Objectives
- Analyze customer product reviews.
- Identify positive and negative opinions.
- Build a machine learning classification model.
- Predict sentiment for new customer reviews.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Streamlit

## Dataset
The project uses the Amazon portion of the UCI Sentiment Labelled Sentences Dataset, containing 1000 reviews.

- Positive reviews: 500
- Negative reviews: 500

## Methodology
1. Dataset collection
2. Data loading and preprocessing
3. Text vectorization using TF-IDF
4. Model training using Logistic Regression
5. Model evaluation
6. Sentiment prediction

## Model Performance
- Training samples: 800
- Testing samples: 200
- Accuracy: 79%

## Project Files
- app.py: Application code
- dataset.csv: Customer review dataset
- sentiment_model.pkl: Trained machine learning model
- requirements.txt: Required Python libraries

## How to Run
Install the required libraries:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Conclusion
The project successfully classifies customer product reviews into positive and negative sentiments using machine learning and NLP.
