
import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "student_id": range(1, n + 1),
    "gender": np.random.choice(["Male", "Female"], n),
    "stream": np.random.choice(
        ["AI_DS", "CSE", "IT", "ECE"],
        n
    ),
    "internships": np.random.randint(0, 4, n),
    "CGPA": np.round(np.random.uniform(5.0, 10.0, n), 2),
    "aptitude_score": np.random.randint(40, 101, n),
    "technical_score": np.random.randint(40, 101, n),
    "communication_score": np.random.randint(40, 101, n)
}

df = pd.DataFrame(data)

# Calculate placement probability
score = (
    (df["CGPA"] - 5) * 0.25
    + df["internships"] * 0.12
    + (df["aptitude_score"] - 40) / 60 * 0.20
    + (df["technical_score"] - 40) / 60 * 0.28
    + (df["communication_score"] - 40) / 60 * 0.15
)

probability = 1 / (1 + np.exp(-4 * (score - 1.5)))

# Generate simulated placement outcomes
df["placed"] = np.random.binomial(1, probability)

# Generate salary for placed students
df["salary_lpa"] = np.where(
    df["placed"] == 1,
    np.round(
        2.5 + df["CGPA"] * 0.35
        + df["technical_score"] * 0.015
        + np.random.normal(0, 0.5, n),
        2
    ),
    0
)

# Save dataset
df.to_csv("data/placement.csv", index=False)

print("500 simulated student records generated!")
print(df.head())
print("\nDataset shape:", df.shape)
print("\nPlacement distribution:")
print(df["placed"].value_counts())
