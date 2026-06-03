import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("student_data.csv")

# Calculate average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Rank students
df["Rank"] = df["Average"].rank(ascending=False, method="dense")

print("\n===== STUDENT PERFORMANCE ANALYSIS =====\n")
print(df)

# Top performer
top_student = df.loc[df["Average"].idxmax()]

print("\n===== TOP PERFORMER =====")
print(f"Name: {top_student['Name']}")
print(f"Average: {top_student['Average']:.2f}")

# Subject averages
print("\n===== SUBJECT AVERAGES =====")
print("Math:", round(df["Math"].mean(), 2))
print("Science:", round(df["Science"].mean(), 2))
print("English:", round(df["English"].mean(), 2))

# Attendance
print("\n===== ATTENDANCE =====")
print("Average Attendance:", round(df["Attendance"].mean(), 2), "%")

# Save report
df.to_csv("student_report.csv", index=False)

# Create chart
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Average"])
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.tight_layout()

plt.savefig("student_performance_chart.png")
plt.show()

print("\nReport saved as student_report.csv")
print("Chart saved as student_performance_chart.png")