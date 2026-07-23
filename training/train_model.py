import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("datasets/resume_dataset_clean.csv")

print("=" * 60)
print("Dataset Shape :", df.shape)
print("=" * 60)

# -----------------------------
# Features & Labels
# -----------------------------

X = df["Resume"]
y = df["Category"]

# -----------------------------
# Encode Labels
# -----------------------------

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)

# -----------------------------
# TF-IDF
# -----------------------------

tfidf = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1,2),
    min_df=2,
    max_df=0.95
)

X_vectorized = tfidf.fit_transform(X)

# -----------------------------
# Train Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)

# -----------------------------
# Models
# -----------------------------

models = {

    "Logistic Regression":
    LogisticRegression(max_iter=1000),

    "Linear SVM":
    LinearSVC(),

    "Naive Bayes":
    MultinomialNB()

}

best_model = None
best_accuracy = 0
best_name = ""

print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print(f"{name} Accuracy : {accuracy*100:.2f}%")

    if accuracy > best_accuracy:

        best_accuracy = accuracy
        best_model = model
        best_name = name

print("\n" + "="*60)
print("Best Model :", best_name)
print("Best Accuracy :", round(best_accuracy*100,2),"%")
print("="*60)

# -----------------------------
# Final Prediction
# -----------------------------

y_pred = best_model.predict(X_test)

print("\nClassification Report\n")

print(classification_report(
    y_test,
    y_pred,
    labels=range(len(label_encoder.classes_)),
    target_names=label_encoder.classes_,
    zero_division=0
))

print("\nConfusion Matrix\n")

print(confusion_matrix(y_test,y_pred))

# -----------------------------
# Save Model
# -----------------------------

joblib.dump(best_model,"models/resume_classifier.pkl")

joblib.dump(tfidf,"models/tfidf.pkl")

joblib.dump(label_encoder,"models/label_encoder.pkl")

print("\n")
print("="*60)
print("Model Saved Successfully!")
print("Location : models/")
print("="*60)