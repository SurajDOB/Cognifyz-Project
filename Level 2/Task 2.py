#Task 2
from data_prep import load_data
import pandas as pd 
import matplotlib.pyplot as plt
df = load_data()

# Drop NaN cuisines first (Look for empty cell and replace or drop)
df['Cuisines'] = df['Cuisines'].fillna("")

# Keep only restaurants with more than one cuisine
multi_cuisines = df[df['Cuisines'].str.contains(",")]

# Count most common multi-cuisine combinations
cuisine_combinations = multi_cuisines['Cuisines'].value_counts().head(10)

print("\n== TOP 10 MULTI-CUISINE COMBINATIONS ==\n")
print(cuisine_combinations)

#Grouping cuisine combos for avg rating
cuisine_rating = df.groupby('Cuisines')['Aggregaterating'].mean().sort_values(ascending=False)
print("\n== AVERAGE RATINGS BY CUISINE COMBINATION ==\n")
print(cuisine_rating.head(10))

#neat view
cuisine_analysis = df.groupby('Cuisines').agg(
    RestaurantCount=('Cuisines','count'),
    AvgRating=('Aggregaterating','mean')
).sort_values(by='RestaurantCount', ascending=False)

print("\n== CUISINE COMBINATION ANALYSIS ==\n")
print(cuisine_analysis.head(10))
