import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib
import nltk
from nltk.corpus import stopwords
import string

nltk.download('stopwords')

# Sample training data
train_data = {
    "text": [
        "Professor not responding to emails",
        "Projector in classroom not working",
        "Library books missing",
        "Fees payment issue",
        "Hostel food quality is poor"
    ],
    "category": ["faculty", "infrastructure", "library", "financial", "hostel"]
}

df = pd.DataFrame(train_data)

# Text preprocessing
def preprocess(text):
    text = text.lower()
    text = ''.join([char for char in text if char not in string.punctuation])
    words = text.split()
    words = [word for word in words if word not in stopwords.words('english')]
    return ' '.join(words)

df['processed_text'] = df['text'].apply(preprocess)

# Train model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['processed_text'])
y = df['category']

model = MultinomialNB()
model.fit(X, y)

# Save model
joblib.dump(model, 'complaint_model.pkl')
joblib.dump(vectorizer, 'tfidf_vectorizer.pkl')

# Prediction function
def predict_category(text):
    model = joblib.load('complaint_model.pkl')
    vectorizer = joblib.load('tfidf_vectorizer.pkl')
    processed_text = preprocess(text)
    X_new = vectorizer.transform([processed_text])
    return model.predict(X_new)[0]