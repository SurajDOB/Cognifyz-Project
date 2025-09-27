from data_prep import load_data
import pandas as pd  
##Task 4
df = load_data()
#Restaurants with online delivery
delivery_counts = df['HasOnlinedelivery'].value_counts()
#Percentage
delivery_percent = (delivery_counts / len(df)) * 100
print("\n===== ONLINE DELIVERY PERCENTAGE =====\n")
print(delivery_percent)
#Avg rating comparison with/without delivery
avg_rating_delivery = df.groupby('HasOnlinedelivery')['Aggregaterating'].mean()
print("\n===== AVERAGE RATINGS BY ONLINE DELIVERY =====\n")
print(avg_rating_delivery)
#DataFrame
online_delivery_analysis = df.groupby('HasOnlinedelivery').agg(
    RestaurantCount=('HasOnlinedelivery', 'count'),
    Percentage=('HasOnlinedelivery', lambda x: (len(x) / len(df)) * 100),
    AvgRating=('Aggregaterating', 'mean')
)
print("\n===== ONLINE DELIVERY ANALYSIS =====\n")
print(online_delivery_analysis)