
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load student data
data = pd.read_csv("student_data.csv")

# Calculate average marks
subjects = ["Maths", "Science", "English"]
data["Average"] = data[subjects].mean(axis=1)

# Calculate grades
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

data["Grade"] = data["Average"].apply(calculate_grade)

# Display results
print("STUDENT PERFORMANCE ANALYSIS")
print(data)

print("\nClass Average:", np.mean(data["Average"]))
print("Highest Average:", data["Average"].max())
print("Lowest Average:", data["Average"].min())

# Create bar chart
plt.figure(figsize=(10, 5))
plt.bar(data["Name"], data["Average"])
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("bar_chart.png")
plt.show()

