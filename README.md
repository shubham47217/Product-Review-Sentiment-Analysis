
# Product Review Sentiment Analysis Using Machine Learning

## 1. Project Overview

Product Review Sentiment Analysis is a machine learning project that analyzes customer reviews and classifies them into two categories: Positive and Negative.

The project uses Natural Language Processing (NLP) techniques and Logistic Regression to predict the sentiment of customer reviews.

## 2. Live Application

The project is deployed using Streamlit Community Cloud.

**Live Website:**

https://appuct-review-sentiment-analysis-6d3zjlh5ackznmp8ayonc7.streamlit.app/

Users can enter a product review and receive an automatic sentiment prediction.

## 3. Project Objectives

- Analyze customer product reviews.
- Identify positive and negative customer opinions.
- Apply Natural Language Processing techniques.
- Develop a machine learning classification model.
- Predict sentiment for new customer reviews.

## 4. Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Streamlit
- Google Colab
- GitHub

## 5. Dataset Description

The project uses the Amazon portion of the UCI Sentiment Labelled Sentences Dataset.

Dataset details:

- Total reviews: 1,000
- Positive reviews: 500
- Negative reviews: 500

Sentiment labels:
- 0 = Negative
- 1 = Positive

Dataset Source:
https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences

## 6. Methodology

The project follows these steps:

1. Dataset collection.
2. Loading the dataset using Pandas.
3. Splitting data into training and testing sets.
4. Converting text into numerical features using TF-IDF.
5. Training the Logistic Regression model.
6. Evaluating the trained model.
7. Predicting sentiment for new customer reviews.
8. Deploying the application using Streamlit.

## 7. Machine Learning Model

The project uses:

- TF-IDF Vectorizer for text feature extraction.
- Logistic Regression for sentiment classification.
- 80% data for training.
- 20% data for testing.

## 8. Model Performance

The model achieved the following results on the test dataset:

- Training samples: 800
- Testing samples: 200
- Model accuracy: 79%

Classification Results:

| Metric | Negative | Positive |
|---|---:|---:|
| Precision | 0.77 | 0.82 |
| Recall | 0.83 | 0.75 |
| F1-Score | 0.80 | 0.78 |

## 9. Project Structure

Product-Review-Sentiment-Analysis/

- README.md
- app.py
- dataset.csv
- sentiment_model.pkl
- requirements.txt

## 10. How to Run the Project

### Step 1: Clone the Repository

git clone https://github.com/shubham47217/Product-Review-Sentiment-Analysis.git

### Step 2: Open the Project Folder

cd Product-Review-Sentiment-Analysis

### Step 3: Install Required Libraries

pip install -r requirements.txt

### Step 4: Run the Application

streamlit run app.py

## 11. Application Features

- Simple and user-friendly interface.
- Customer review input.
- Automatic sentiment prediction.
- Positive and Negative sentiment display.
- Machine learning-based classification.

## 12. Conclusion

The project successfully demonstrates the application of Natural Language Processing and Machine Learning in customer review analysis.

The Logistic Regression model classifies customer reviews into positive and negative sentiments with an accuracy of 79% on the test dataset.

The Streamlit application provides an easy-to-use interface for testing new customer reviews.

## 13. Future Scope

- Support for neutral sentiment classification.
- Use larger review datasets.
- Improve prediction accuracy.
- Add sentiment analysis dashboards.
- Support multiple product categories.

## 14. Author

Developed as an Academic AI/ML Major Project.

Technologies: Python, NLP and Machine Learning.
