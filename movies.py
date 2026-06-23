import pandas as pd

movies=pd.read_csv("movies.csv")
ratings=pd.read_csv("ratings.csv")

movies["year"]=movies["title"].str.extract(r"\((\d{4})\)")
movies["title"] = movies["title"].str.replace(r"\(\d{4}\)", "", regex=True).str.strip()

print(movies.head())

movies["genres"]=movies["genres"].strr.split("|")
print(movies.head())

movies_encoded=movies.copy()

for index, row in movies_encoded.iterrows():
    for genre in row["genres"]:
        movies_encoded.at[index,genre]=1
movies_encoded=movies_encoded.fillna(0)

print(movies_encoded.heads())

ratings=ratings.drop("timestamp",axis=1)

user_input=[
    {"title" : "Grand Slam", "rating" : 5.6},
    {"title" : "Zero", "rating" : 7},
    {"title" : "Jumanji", "rating" : 8.0},
    {"title" : "Toy Story", "rating" : 4.5}
]

user_movies=pd.DataFrame(user_input)

input_movies=movies[movies["title"].isin(user_movies["title"])]

user_movies=pd.merge(input_movies, user_movies, on="title")