import pandas as pd
data = {
    "Name": ["Arun", "Banu", "Charan", "Divya", "Esha", "Farhan"],
    "Python": [80, 65, 90, 55, 75, 88],
    "Java": [75, 70, 85, 60, 80, 90],
    "ML": [85, 60, 95, 65, 70, 92],
    "Attendance": [90, 80, 95, 70, 85, 92]
}
df = pd.DataFrame(data)
print("Q40 - Original DataFrame:")
print(df)
print("\nQ41 - First 3 Rows:")
print(df.head(3))
print("\nQ42 - Number of Rows and Columns:")
print(df.shape)
print("\nQ43 - Average Marks:")
print(df[["Python", "Java", "ML"]].mean())
print("\nQ44 - Student with Highest ML Marks:")
print(df.loc[df["ML"].idxmax()])
print("\nQ45 - Students with Python Marks Greater Than 75:")
print(df[df["Python"] > 75])
df["Total"] = df[["Python", "Java", "ML"]].sum(axis=1)
print("\nQ46 - DataFrame with Total:")
print(df)
df["Average"] = df[["Python", "Java", "ML"]].mean(axis=1)
print("\nQ47 - DataFrame with Average:")
print(df)
sorted_df = df.sort_values(by="Average", ascending=False)
print("\nQ48 - Sorted DataFrame:")
print(sorted_df)
df.to_csv("student_marks.csv", index=False)
print("\nQ49 - DataFrame exported successfully to student_marks.csv")
