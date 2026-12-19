import pandas as pd

df = pd.read_csv("data/raw/sales.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df["status"].value_counts())
print("Duplicados:", df.duplicated().sum())