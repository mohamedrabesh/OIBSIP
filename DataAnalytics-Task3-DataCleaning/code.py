import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dirty data.csv")

print("="*60)
print("DATASET PREVIEW")
print("="*60)
print(df.head())

before_rows = df.shape[0]
before_duplicates = df.duplicated().sum()
before_nulls = df.isnull().sum().sum()

print("\nDataset Shape :", df.shape)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows :", before_duplicates)

print("\nData Types")
print(df.dtypes)

print("\nDescriptive Statistics")
print(df.describe(include='all'))

print("\n==============================")
print("DATA QUALITY REPORT")
print("==============================")

print("\nNull Values per Column")
print(df.isnull().sum())

print("\nDuplicate Rows :", df.duplicated().sum())

print("\nColumn Data Types")
print(df.dtypes)

if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)

duplicates_before = df.duplicated().sum()
df.drop_duplicates(inplace=True)
duplicates_removed = duplicates_before - df.duplicated().sum()

print("\nDuplicates Removed :", duplicates_removed)


df["Sex"] = df["Sex"].astype(str).str.strip().str.lower()


df["Sex"] = df["Sex"].replace({
    "male":"Male",
    "m":"Male",
    "female":"Female",
    "f":"Female"
})

df["Embarked"] = df["Embarked"].astype(str).str.strip().str.upper()

df["Fare"] = df["Fare"].astype(str).str.replace("$","", regex=False)
df["Fare"] = pd.to_numeric(df["Fare"], errors="coerce")

df["SibSp"] = pd.to_numeric(df["SibSp"], errors="coerce")

df["Age"].fillna(df["Age"].median(), inplace=True)

df["Fare"].fillna(df["Fare"].median(), inplace=True)

df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

df["SibSp"].fillna(df["SibSp"].median(), inplace=True)

df["Cabin"] = df["Cabin"].fillna(method="ffill")

df["Cabin"].fillna("Unknown", inplace=True)

df["PassengerId"] = df["PassengerId"].astype(str)

df["Survived"] = df["Survived"].astype(int)

df["Pclass"] = df["Pclass"].astype(int)

df["Age"] = df["Age"].astype(float)

df["Fare"] = df["Fare"].astype(float)

df["SibSp"] = df["SibSp"].astype(int)

numeric_columns = ["Age","Fare"]

for col in numeric_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = ((df[col] < lower) | (df[col] > upper)).sum()

    print(f"\n{col} Outliers : {outliers}")

    
    df[col] = np.where(df[col] < lower, lower, df[col])
    df[col] = np.where(df[col] > upper, upper, df[col])

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
sns.boxplot(y=df["Age"])
plt.title("Age")

plt.subplot(1,2,2)
sns.boxplot(y=df["Fare"])
plt.title("Fare")

plt.tight_layout()
plt.show()

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

after_rows = df.shape[0]
after_duplicates = df.duplicated().sum()
after_nulls = df.isnull().sum().sum()

summary = pd.DataFrame({
    "Metric":[
        "Row Count",
        "Duplicate Rows",
        "Total Missing Values"
    ],
    "Before":[
        before_rows,
        before_duplicates,
        before_nulls
    ],
    "After":[
        after_rows,
        after_duplicates,
        after_nulls
    ]
})

print("\n==============================")
print("BEFORE vs AFTER SUMMARY")
print("==============================")
print(summary)

print("\nFinal Data Types")
print(df.dtypes)

print("\nDataset Shape :", df.shape)

df.to_csv("cleaned_dirty_data.csv", index=False)

print("\nCleaning Completed Successfully!")
print("File Saved as : cleaned_dirty_data.csv")