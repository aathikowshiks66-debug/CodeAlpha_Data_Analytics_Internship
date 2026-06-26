import pandas as pd

# Load dataset
df = pd.read_csv("titanic.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Survival Rate
print("\nSurvival Count:")
print(df['Survived'].value_counts())

# Gender Distribution
print("\nGender Distribution:")
print(df['Sex'].value_counts())

# Passenger Class Distribution
print("\nPassenger Class Distribution:")
print(df['Pclass'].value_counts())

# Average Age
print("\nAverage Age:")
print(df['Age'].mean())

# Survival by Gender
print("\nSurvival by Gender:")
print(pd.crosstab(df['Sex'], df['Survived']))
