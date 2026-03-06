import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data/salaries.csv")

# Show first rows
print(data.head())

# Count jobs by year
job_trend = data['work_year'].value_counts().sort_index()

print(job_trend)

# Plot graph
job_trend.plot(kind='line', marker='o')

plt.title("AI Job Trend by Year")
plt.xlabel("Year")
plt.ylabel("Number of Jobs")

plt.show()

top_jobs = data['job_title'].value_counts().head(10)

top_jobs.plot(kind='bar')

plt.title("Top AI Job Roles")
plt.xlabel("Job Title")
plt.ylabel("Number of Jobs")

plt.xticks(rotation=45)

plt.show()