#Task 1
from data_prep import load_data
import pandas as pd 
import matplotlib.pyplot as plt
# Histogram of ratings
df = load_data()
plt.figure(figsize=(7,5))
plt.hist(df['Aggregaterating'], bins=10, color='skyblue', edgecolor='black')  # 👈 check column name
plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Restaurants")
plt.savefig("Task1_RatingDistribution.png")
plt.show()

# Define bins (0–5 with step of 0.5)
bins = [0, 1, 2, 3, 4, 5]
labels = ["0-1", "1-2", "2-3", "3-4", "4-5"]

df['Ratingrange'] = pd.cut(df['Aggregaterating'], bins=bins, labels=labels, include_lowest=True)

# Count per range
rating_range_counts = df['Ratingrange'].value_counts().sort_index()
print("\n===== RATING RANGE DISTRIBUTION =====\n")
print(rating_range_counts)

# Most common rating range
most_common_range = rating_range_counts.idxmax()
print("\n ==Most common rating range==\n", most_common_range)

#Avg votes 
avg_votes = df['Votes'].mean()
print("\n ==Average number of votes received by restaurants==\n", round(avg_votes, 2))

