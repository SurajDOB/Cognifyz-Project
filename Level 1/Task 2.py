from data_prep import load_data
import pandas as pd
##Task 2
df = load_data()
#City with highest restaurants 
city_counts = df['City'].value_counts()
print("\n==== City with most restaurants =====\n")
print(city_counts.head(1))  #top city only 
#Avg ratings in each city
avg_rating_city = df.groupby('City')['Aggregaterating'].mean().sort_values(ascending=False)
print("\n===== AVERAGE RATING IN EACH CITY =====\n")
print(avg_rating_city)
#City with highsest avg rating
print("\n===== CITY w/ HIGHEST AVG RATING  =====\n")
print(avg_rating_city.head(1))
#DataFrame 
city_analysis = df.groupby('City').agg(
    RestaurantCount=('City', 'count'),
    AvgRating=('Aggregaterating', 'mean')
).sort_values(by='RestaurantCount', ascending=False)

print("\n===== CITY ANALYSIS =====\n")
print(city_analysis)