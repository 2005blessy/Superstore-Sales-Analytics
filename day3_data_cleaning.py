import pandas as pd
df = pd.read_csv("../Dataset/Sample - Superstore.csv", encoding="latin1")

print("=" * 50)
print("DATA CLEANING")
print("=" * 50)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())