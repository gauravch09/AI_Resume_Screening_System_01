from utils.predictor import predict_resume_role

sample_resume = """
Python
Machine Learning
Pandas
NumPy
SQL
Flask
TensorFlow
Scikit-learn
Power BI
Data Analysis
"""

role, confidence, top_roles = predict_resume_role(sample_resume)

print("Predicted Role :", role)

print("Confidence :", confidence)

print("\nTop 3 Roles")

for r, c in top_roles:
    print(r, "-", c, "%")