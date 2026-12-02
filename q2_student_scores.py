# Q2: Fetch student scores from an API -> average -> bar chart
# Assumption: no public student-scores API exists, so I serve students.json as a
# local API with:  python -m http.server 8000
# For a real API, only the URL changes.
import requests
import matplotlib.pyplot as plt

URL = "http://localhost:8000/students.json"
students = requests.get(URL, timeout=5).json()

# Keep only valid records (skip blank names / text like "absent")
valid = [s for s in students if s["name"] and isinstance(s["score"], (int, float))]

average = sum(s["score"] for s in valid) / len(valid)
print("Valid records:", len(valid), "| Skipped:", len(students) - len(valid))
print("Average score:", round(average, 2))

# Bar chart: one bar per student + a dashed line for the class average
names = [s["name"] for s in valid]
scores = [s["score"] for s in valid]
plt.figure(figsize=(7, 3.5))
plt.bar(names, scores, color="steelblue")
plt.axhline(average, color="red", linestyle="--", label=f"Average = {average:.1f}")
plt.ylabel("Score")
plt.title("Student Test Scores")
plt.legend(loc="lower right")
plt.tight_layout()
plt.savefig("student_scores.png", dpi=150)
