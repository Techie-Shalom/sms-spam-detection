
# 📩 SMS Spam Detection System

## Project Overview
An intelligent SMS classification system that uses Machine Learning and Natural Language Processing (NLP) to identify whether a text message is **Spam** or **Ham (Legitimate)**.

## 🎯 Project Objectives
- Analyse and clean SMS message data.
- Apply NLP techniques to process text messages.
- Convert text into numerical features using TF-IDF.
- Train and compare multiple machine learning models.
- Evaluate model performance.
- Develop an interactive application for SMS classification.

## 📊 Dataset
The project uses an SMS dataset containing 5,572 messages, labelled as:
- Ham: Legitimate messages.
- Spam: Unwanted or fraudulent messages.

## 🛠️ Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- NLTK
- Scikit-learn
- Streamlit
- Joblib

## 🤖 Machine Learning Models
1. Naive Bayes
2. Logistic Regression
3. Support Vector Machine (SVM)

## ⚙️ Project Workflow
1. Data loading and inspection
2. Data cleaning
3. Exploratory Data Analysis
4. Text preprocessing
5. Tokenisation and stemming
6. TF-IDF feature extraction
7. Model training
8. Model evaluation
9. Error analysis
10. Streamlit application development

## 🚀 Running the Application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## 📁 Project Structure

```text
sms_spam_detection_project/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
├── notebooks/
└── reports/
```

## 📈 Model Evaluation
Model performance was compared using:
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrices

Detailed results are available in the `reports/` folder.

## 📸 Application Preview

![SMS Spam Detector](screenshots/sms_spam_detector.png)



## 💻 Application Features
- User-friendly interface
- SMS message input
- Automatic message preprocessing
- Spam or Ham prediction

## 👩‍💻 Author
Developed as part of an AI and Machine Learning capstone project.