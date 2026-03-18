import matplotlib.pyplot as plt
import seaborn as sns
from data_loader import load_outbreak_data
from tracker import OutbreakTracker
df = load_outbreak_data('04_outbreak_data.csv')

print(df)

tracker = OutbreakTracker()

tracker.populate_from_dataframe(df)

# Sample usage for line chart
country = tracker.get_country("Nigeria")
dates, cases = country.get_trend_data()

plt.figure(figsize=(10, 5))
plt.plot(dates, cases, marker='o', color='teal', label='Monthly Cases')
plt.title(f"Disease Trend: {country.name}")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

# Sample usage for bar charts
comp_df = tracker.get_comparison_df()

plt.figure(figsize=(12, 6))
sns.barplot(data=comp_df, x='country', y='total_cases', palette='viridis')
plt.title("Total Cases Across African Countries")
plt.xticks(rotation=45)
plt.ylabel("Cumulative Cases")
plt.show()
