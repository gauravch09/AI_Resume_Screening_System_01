import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

DATABASE_PATH = os.path.join(BASE_DIR, "database", "resume.db")

MODEL_FOLDER = os.path.join(BASE_DIR, "models")

DATASET_FOLDER = os.path.join(BASE_DIR, "datasets")

SECRET_KEY = "ResumeScreening2026"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(MODEL_FOLDER, exist_ok=True)
os.makedirs(DATASET_FOLDER, exist_ok=True)