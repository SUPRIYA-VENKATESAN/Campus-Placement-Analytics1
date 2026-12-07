
import pandas as pd
import sqlite3

# Read CSV dataset
df = pd.read_csv("data/placement.csv")

# Connect to SQLite database
connection = sqlite3.connect("database/placement.db")

# Store dataset as a SQL table
df.to_sql(
    "students",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Execute SQL queries
queries = {
    "Total Students":
        "SELECT COUNT(*) FROM students",

    "Placed Students":
        "SELECT COUNT(*) FROM students WHERE placed = 1",

    "Average CGPA":
        "SELECT ROUND(AVG(CGPA), 2) FROM students",

    "Average Salary":
        "SELECT ROUND(AVG(salary_lpa), 2) FROM students WHERE placed = 1",

    "Placement by Stream":
        """SELECT stream,
        ROUND(AVG(placed) * 100, 2) AS placement_percentage
        FROM students
        GROUP BY stream"""
}

for title, query in queries.items():
    print("\n", title)
    result = pd.read_sql_query(query, connection)
    print(result)

connection.close()
