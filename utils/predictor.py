import joblib
import numpy as np

# Load saved model
model = joblib.load("models/resume_classifier.pkl")
tfidf = joblib.load("models/tfidf.pkl")
label_encoder = joblib.load("models/label_encoder.pkl")


def predict_resume_role(resume_text):
    """
    Predict role from resume text.
    Returns:
    - predicted role
    - confidence
    - top 3 predictions
    """

    # Convert text to TF-IDF
    resume_vector = tfidf.transform([resume_text])

    # Predict class
    prediction = model.predict(resume_vector)[0]
    predicted_role = label_encoder.inverse_transform([prediction])[0]

    confidence = 100
    top_roles = [(predicted_role, 100)]

    # Try probability prediction
    if hasattr(model, "predict_proba"):
        try:
            probabilities = model.predict_proba(resume_vector)[0]

            top_indices = np.argsort(probabilities)[::-1][:3]

            top_roles = []

            for idx in top_indices:
                role = label_encoder.inverse_transform([idx])[0]
                score = round(probabilities[idx] * 100, 2)
                top_roles.append((role, score))

            confidence = round(max(probabilities) * 100, 2)

        except Exception as e:
            print("Predict_proba Error:", e)

    return predicted_role, confidence, top_roles