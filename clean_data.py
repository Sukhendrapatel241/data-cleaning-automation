import pandas as pd

df = pd.read_csv("raw_data.csv")

df = df.drop_duplicates()
df = df.fillna("Unknown")
df.columns = df.columns.str.lower()

df.to_csv("cleaned_data.csv", index=False)

print("Cleaned dataset saved")