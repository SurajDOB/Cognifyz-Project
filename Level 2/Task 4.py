#Task 4
from data_prep import load_data
import pandas as pd 
import matplotlib.pyplot as plt
df = load_data()

#count how many time restraunt name appears 
chain_counts = df['RestaurantName'].value_counts()

#look for more than once and filter them 
restaurants_chains = chain_counts[chain_counts > 1]
print("Restaurant chains :\n", restaurants_chains)


#Analyzing restaurant chain's rating and popularity

#groupinging chains and calculating chains 
print("\n===== Rest. chain's rating/popularity analysis =====\n")
chain_stats = df.groupby('RestaurantName').agg({
    'Aggregaterating': 'mean',   # average rating
    'Votes': 'mean',             # average votes (popularity)
    'RestaurantID': 'count'      # number of outlets
}).rename(columns={'RestaurantID': 'OutletCount'})

chain_stats = chain_stats[chain_stats['OutletCount'] > 1]

#sort by outlet count/rating
chain_stats_sorted = chain_stats.sort_values(by='OutletCount', ascending=False)
print(chain_stats_sorted.head(10))