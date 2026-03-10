import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# load data
movies = pd.read_csv("dataset/movies.csv")
ratings = pd.read_csv("dataset/ratings.csv")

# merge data
data = pd.merge(ratings, movies, on="movieId")

# create pivot table
movie_matrix = data.pivot_table(index='title', columns='userId', values='rating').fillna(0)

# compute similarity
similarity = cosine_similarity(movie_matrix)

# save files
pickle.dump(movie_matrix, open("movies.pkl", "wb"))
pickle.dump(similarity, open("similarity.pkl", "wb"))

print("Model saved successfully")