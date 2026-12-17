import pandas as pd

data = {
    "Movie Name": [
        "The Shawshank Redemption",
        "The Godfather",
        "The Dark Knight",
        "The Godfather Part II",
        "12 Angry Men",
        "Schindler's List",
        "The Lord of the Rings",
        "Pulp Fiction",
        "The Good, the Bad and the Ugly",
        "Forrest Gump"
    ],
    "Year": [1994, 1972, 2008, 1974, 1957, 1993, 2003, 1994, 1966, 1994],
    "IMDb Rating": [9.3, 9.2, 9.0, 9.0, 9.0, 9.0, 9.0, 8.9, 8.8, 8.8]
}

df = pd.DataFrame(data)

df.to_csv("imdb_movies.csv", index=False)

print(df)
print("\nTotal Movies:", len(df))
print("Data saved successfully!")
print("\nHighest Rated Movie:")
highest = df.loc[df["IMDb Rating"].idxmax()]
print(highest)

print("\nAverage IMDb Rating:")
print(df["IMDb Rating"].mean())

print("\nMovies Released After 2000:")
print(df[df["Year"] > 2000])
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.bar(df["Movie Name"], df["IMDb Rating"])

plt.xlabel("Movie Name")
plt.ylabel("IMDb Rating")
plt.title("IMDb Movie Rating Analysis")

plt.xticks(rotation=90)
plt.tight_layout()

print("\n--- Movie Search ---")

search_name = input("Enter Movie Name: ")

search_result = df[
    df["Movie Name"].str.contains(
        search_name, case=False, na=False
    )
]

if not search_result.empty:
    print("\nMovie Found!")
    print(search_result)
else:
    print("Movie Not Found!")