import streamlit as st
import pickle
import os

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load model files
movies_path = os.path.join(BASE_DIR, "model", "movies.pkl")
similarity_path = os.path.join(BASE_DIR, "model", "similarity.pkl")

movies = pickle.load(open(movies_path, "rb"))
similarity = pickle.load(open(similarity_path, "rb"))


# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:11]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies


# Streamlit UI
st.title("🎬 Movie Recommendation System")

# Movie dropdown
selected_movie = st.selectbox(
    "Select Movie",
    movies['title'].values
)

# Recommend button
if st.button("Recommend"):

    recommendations = recommend(selected_movie)

    for movie in recommendations:
        st.write(movie)