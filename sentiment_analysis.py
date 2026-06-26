import pandas as pd

# Load dataset
df = pd.read_csv("IMDB-Dataset.csv")

# First 5 rows
print("First 5 Reviews:")
print(df.head())

# Dataset info
print("\nDataset Information:")
print(df.info())

# Sentiment counts
print("\nSentiment Distribution:")
print(df['sentiment'].value_counts())

# Sentiment percentages
print("\nSentiment Percentage:")
print(df['sentiment'].value_counts(normalize=True) * 100)
