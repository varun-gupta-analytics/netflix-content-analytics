import pandas as pd
df=pd.read_csv("netflix_data.csv")
print(df.type.value_counts())
print(df.genre.value_counts())
print(df.country.value_counts().head(10))
print(df.groupby("release_year")["rating"].mean())
