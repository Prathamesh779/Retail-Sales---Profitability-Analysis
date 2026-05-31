import pandas as pd

df = pd.read_csv("data/Sample - Superstore.csv", encoding='latin1')

print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("\nDataset Info:")
print(df.info())

df.to_csv("data/cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully.")