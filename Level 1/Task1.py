from data_prep import load_data
import pandas as pd   
##TASK 1
df = load_data()
print("\n" * 2)
print(df.columns) #checking for cuisines column
#cuisine count
print("\n" * 2)
top_cuisines = df['Cuisines'].value_counts().head(3)
print("\n==== Top 3 CUISINES ====\n")
print(top_cuisines)
# Total Restaurants and Percentage 
total_restaurants = len(df)
top_cuisines_percent = (top_cuisines / total_restaurants) * 100
print("\n==== Top 3 Cuisines percentage at restaurants ====\n")
print(top_cuisines_percent)
#Dataframe with count and percentage
print("\n==== TASK 1 ====\n")
result = pd.DataFrame({
    'Count': top_cuisines,
    'Percentage': top_cuisines_percent
})
print(result)
