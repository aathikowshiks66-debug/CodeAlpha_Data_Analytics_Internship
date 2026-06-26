import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("IMDB-Dataset.csv")

# Count sentiments
sentiment_counts = df['sentiment'].value_counts()

# Bar Chart
plt.figure(figsize=(6,4))
sentiment_counts.plot(kind='bar')
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
sentiment_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sentiment Percentage")
plt.ylabel("")
plt.show()
