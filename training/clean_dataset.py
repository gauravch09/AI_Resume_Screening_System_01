import pandas as pd
import re

df = pd.read_csv("datasets/resume_dataset.csv")

print("Original Shape:", df.shape)

df.dropna(inplace=True)

def clean_resume(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"\S+@\S+", " ", text)
    text = re.sub(r"\+?\d[\d\s\-]{8,}\d", " ", text)
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

df["Resume"] = df["Resume"].apply(clean_resume)

print("After Cleaning:", df.shape)

df.to_csv("datasets/resume_dataset_clean.csv", index=False)

print("Dataset Saved Successfully!")