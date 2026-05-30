import pandas as pd

# Load dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding='latin1')

# Display first rows
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date columns
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Dataset info
print("\nDataset Info:")
print(df.info())

# Save cleaned dataset
df.to_csv("data/cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully.")