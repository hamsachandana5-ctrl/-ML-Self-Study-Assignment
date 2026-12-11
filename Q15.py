
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Q50: Load the dataset from the same folder as this Python file
folder_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder_path, "StudentsPerformance.csv")

if not os.path.exists(file_path):
    print("ERROR: StudentsPerformance.csv not found!")
    print("Please place StudentsPerformance.csv inside the Assignment ML folder.")
    exit()

df = pd.read_csv(file_path)

print("Q50 - Dataset Loaded Successfully")
print(df)

# Q51: Display first 10 and last 5 rows
print("\nQ51 - First 10 Rows:")
print(df.head(10))

print("\nQ51 - Last 5 Rows:")
print(df.tail(5))

# Q52: Display number of rows and columns
print("\nQ52 - Dataset Shape:")
print(df.shape)

# Q53: Display column names and data types
print("\nQ53 - Column Names:")
print(df.columns)

print("\nQ53 - Data Types:")
print(df.dtypes)

# Q54: Check missing values
print("\nQ54 - Missing Values:")
print(df.isnull().sum())

# Q55: Check and remove duplicate rows
print("\nQ55 - Duplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates Removed")
print("Updated Shape:", df.shape)

# Identify numerical columns
numeric_columns = df.select_dtypes(include=np.number).columns

# Q56: Calculate mean, median, mode and standard deviation
print("\nQ56 - Statistical Analysis:")

print("\nMean:")
print(df[numeric_columns].mean())

print("\nMedian:")
print(df[numeric_columns].median())

print("\nMode:")
print(df[numeric_columns].mode().iloc[0])

print("\nStandard Deviation:")
print(df[numeric_columns].std())

# Q57: Handle missing values
for column in df.columns:
    if df[column].dtype == "object":
        if df[column].isnull().any():
            df[column] = df[column].fillna(df[column].mode()[0])
    else:
        if df[column].isnull().any():
            df[column] = df[column].fillna(df[column].median())

print("\nQ57 - Missing Values Handled:")
print(df.isnull().sum())

# Q58: Plot two histograms
plt.figure(figsize=(8, 5))
plt.hist(df["math score"], bins=10, edgecolor="black")
plt.title("Distribution of Math Scores")
plt.xlabel("Math Score")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["reading score"], bins=10, edgecolor="black")
plt.title("Distribution of Reading Scores")
plt.xlabel("Reading Score")
plt.ylabel("Frequency")
plt.show()

# Q59: Plot two box plots
plt.figure(figsize=(8, 5))
sns.boxplot(x=df["math score"])
plt.title("Box Plot of Math Scores")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x=df["reading score"])
plt.title("Box Plot of Reading Scores")
plt.show()

# Q60: Create correlation heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(
    df[numeric_columns].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.show()

# Q61: Create two scatter plots
plt.figure(figsize=(8, 5))
plt.scatter(df["math score"], df["reading score"])
plt.title("Math Score vs Reading Score")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["math score"], df["writing score"])
plt.title("Math Score vs Writing Score")
plt.xlabel("Math Score")
plt.ylabel("Writing Score")
plt.show()

# Q62: Detect outliers using IQR method
print("\nQ62 - Outlier Detection:")

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Number of Outliers:", len(outliers))

# Q63: Save cleaned dataset
output_path = os.path.join(folder_path, "Cleaned_StudentsPerformance.csv")

df.to_csv(output_path, index=False)

print("\nQ63 - Cleaned Dataset Saved Successfully!")
print("File Location:", output_path)
