#Task 3
from data_prep import load_data
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
df = load_data()

#Coordinates for visuals 
df = df.dropna(subset=['Longitude', 'Latitude'])

#Scatter plot for locations
plt.figure(figsize=(10, 8))
plt.scatter(df['Longitude'], df['Latitude'], alpha=0.4, s=10, c='red')
plt.title("Restaurant Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()

#Cluster of restaurants 
plt.figure(figsize=(10, 8))
sns.kdeplot(
    x=df['Longitude'], y=df['Latitude'],
    fill=True, cmap="Reds", thresh=0.05, levels=100
)
plt.title("Density of Restaurants")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()

