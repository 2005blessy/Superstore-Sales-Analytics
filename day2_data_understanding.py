import pandas as pd
df=pd.read_csv("../Dataset/Sample - Superstore.csv",encoding="latin1")
# print("=" * 50)
# print("1. first 5 rows")
# print("=" * 50)
# print(df.head())

# print("\n"+"=" * 50)
# print("2. shape of dataset")
# print("=" * 50)
# print(df.shape)

# print("\n"+"=" * 50)
# print("3. column names")
# print("=" * 50)
# print(df.columns)

# print("\n"+"=" * 50)
# print("4. dataset information")
# print("=" * 50)
# print(df.info())

# print("\n"+"=" * 50)
# print("5. missing values")
# print("=" * 50)
# print(df.isnull().sum())

# print("\n"+"=" * 50)
# print("6.stastical summary")
# print("=" * 50)
# print(df.describe())

# print("\n"+"=" * 50)
# print("7. duplicate rows")
# print("=" * 50)
# print(df.duplicated().sum())

print("\n" + "=" * 50)
print("8. Unique Categories")
print("=" * 50)

print("Ship Modes:")
print(df["Ship Mode"].unique())

print("\nSegments:")
print(df["Segment"].unique())

print("\nRegions:")
print(df["Region"].unique())

print("\nCategories:")
print(df["Category"].unique())

print("\n" + "=" * 50)
print("9. Number of Unique Values")
print("=" * 50)
print(df.nunique())

print("\n" + "=" * 50)
print("10. Most Frequent Values")
print("=" * 50)

print(df["Category"].value_counts())

print("\n")

print(df["Region"].value_counts())

print("\n")

print(df["Ship Mode"].value_counts())