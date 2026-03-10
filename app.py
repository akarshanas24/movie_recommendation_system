import streamlit as st
import pickle

movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

movie_list = movies.index.values

st.title("Movie Recommendation System")

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

def recommend(movie):

    movie_index = movies.index.get_loc(movie)
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended = []

    for i in movie_list:
        recommended.append(movies.index[i[0]])

    return recommended


if st.button("Recommend"):

    recommendations = recommend(selected_movie)

    for movie in recommendations:
        st.write(movie)