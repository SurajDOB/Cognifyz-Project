# import nltk
# nltk.download('stopwords')

from data_prep import load_data
import pandas as pd
import matplotlib.pyplot as plt
import re
from collections import Counter
from nltk.corpus import stopwords

df = load_data()
reviews = df['Ratingtext'].dropna().astype(str)

#basic text cleaning function
def clean_text(text):
    text = text.lower()                      # lowercase
    text = re.sub('r[^a-z\s]', '', text)     # remove punctuation/numbers
    words = text.split()
    words = [w for w in words if w not in stopwords.words('english')]  #remove stopwords
    return words

#looking for common positive/negative words 
positive_reviews = df[df['Aggregaterating'] >= 4]['Ratingtext'].dropna().astype(str)
positive_words = []
for text in positive_reviews:
    positive_words.extend(clean_text(text))

negative_reviews = df[df['Aggregaterating'] <= 3]['Ratingtext'].dropna().astype(str)
negative_words = []
for text in negative_reviews:
    negative_words.extend(clean_text(text))

#most commons
print("Top Positive Words:\n", Counter(positive_words).most_common(20))
print("\nTop Negative Words:\n", Counter(negative_words).most_common(20))


#Reviewing avg length 
df['ReviewLength'] = df['Ratingtext'].dropna().astype(str).apply(lambda x: len(x.split()))
# Average length
avg_length = df['ReviewLength'].mean()
print("Average Review Length:", avg_length)


# # Scatter plot
# plt.figure(figsize=(8,5))
# plt.scatter(df['ReviewLength'], df['Aggregaterating'], alpha=0.3)
# plt.xlabel("Review Length (words)")
# plt.ylabel("Aggregate Rating")
# plt.title("Review Length vs Rating")
# plt.show()

#BAR CHART
# Make sure Ratingtext exists and handle NaN
df['Ratingtext'] = df['Ratingtext'].astype(str).fillna("")
#create review_length column
df['review_length'] = df['Ratingtext'].apply(len)
avg_lengths = df.groupby('Aggregaterating')['review_length'].mean()
avg_lengths.plot(kind='bar', figsize=(8,5))
plt.title("Average Review Length by Rating")
plt.ylabel("Average Length")
plt.xlabel("Rating")
plt.show()

# Correlation
correlation = df['ReviewLength'].corr(df['Aggregaterating'])
print("Correlation between Review Length & Rating:", correlation)