from data_prep import load_data
import pandas as pd
import matplotlib.pyplot as plt
#Task 3
df = load_data()
#PriceRangeCount
price_counts = df['Pricerange'].value_counts().sort_index()
print("\n===== PRICE RANGE COUNTS =====\n")
print(price_counts)
#CalculatePercentage
price_percent = (price_counts / len(df)) * 100
print("\n===== PRICE RANGE PERCENTAGES =====\n")
print(price_percent)
#DataFrame
price_distribution = pd.DataFrame({
    'RestaurantCount': price_counts,
    'Percentage': price_percent.round(2)  # roundvalues for neatness
})
print("\n===== PRICE RANGE DISTRIBUTION =====\n")
print(price_distribution)
#Mapping numeric ranges to categories
price_labels = {
    1: "Cheap",
    2: "Moderate",
    3: "Expensive",
    4: "Very Expensive"
}
# Create a new column with readable labels
df['PriceCategory'] = df['Pricerange'].map(price_labels)
#Restaurants count in each category
price_counts = df['PriceCategory'].value_counts().reindex(price_labels.values())
#BarChart
plt.figure(figsize=(7,5))
bars = plt.bar(price_counts.index, price_counts.values, color='skyblue', edgecolor='black')
# Add percentages on top of bars
total = len(df)
for bar in bars:
    height = bar.get_height()
    percent = (height / total) * 100
    plt.text(bar.get_x() + bar.get_width()/2, height + 50, f"{percent:.1f}%", 
             ha='center', va='bottom', fontsize=10)
plt.title("Distribution of Price Categories")
plt.xlabel("Price Category")
plt.ylabel("Number of Restaurants")
plt.show()