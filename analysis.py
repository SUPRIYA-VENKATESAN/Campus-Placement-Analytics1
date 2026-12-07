
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("data/placement.csv")

# Display first five records
print("\n--- STUDENT DATA ---")
print(df.head())

# Dataset information
print("\n--- DATASET INFORMATION ---")
print(df.info())

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Total number of students
total_students = len(df)

# Count placed students
placed_students = df["placed"].sum()

# Calculate placement percentage
placement_percentage = (placed_students / total_students) * 100

print("\n--- PLACEMENT SUMMARY ---")
print("Total Students:", total_students)
print("Placed Students:", placed_students)
print("Placement Percentage:", round(placement_percentage, 2), "%")

# Average CGPA
print("\nAverage CGPA:", round(df["CGPA"].mean(), 2))

# Average salary of placed students
placed_data = df[df["placed"] == 1]

print(
    "Average Salary:",
    round(placed_data["salary_lpa"].mean(), 2),
    "LPA"
)

# Placement by stream
print("\n--- PLACEMENT BY STREAM ---")
print(df.groupby("stream")["placed"].mean() * 100)

# Visualize placement distribution
sns.countplot(data=df, x="placed")
plt.title("Student Placement Distribution")
plt.xlabel("Placement Status (0 = Not Placed, 1 = Placed)")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()
