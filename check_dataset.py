import pandas as pd

df = pd.read_csv("datasets/resume_dataset_clean.csv")

print("Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nCategory Distribution:")
print(df["Category"].value_counts())

print("\nFirst Resume:")
print(df["Resume"].iloc[0][:500])  # First 500 characters