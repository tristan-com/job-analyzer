import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/jobs.csv")

keywords = ["Python", "C++", "SQL", "JavaScript", "engineer", "developer", "data"]

results = {}

for keyword in keywords:
    count = df["Description"].str.lower().str.contains(keyword.lower(), na=False).sum()
    results[keyword] = count

results = dict(sorted(results.items(), key=lambda x: x[1], reverse=True))

print("📊 Skill Demand Analysis:\n")

for key, value in results.items():
    print(f"{key}: {value}")

print(f"\nTotal Jobs Analyzed: {len(df)}")

plt.bar(results.keys(), results.values())
plt.title("Skill Demand in Job Market")
plt.xlabel("Skills")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("data/skills_chart.png")
print("Chart saved as data/skills_chart.png")