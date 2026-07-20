import streamlit as st
import pickle

def show():

    st.image("assets/movie_banner.jpeg", use_container_width=True)

    st.title("🎬 Movie Recommendation System")

    st.write("Search for your favourite movie and get similar movie recommendations.")

    st.divider()

    import os

    st.write("Current Folder:", os.getcwd())
    st.write("Models folder exists:", os.path.exists("models"))
    st.write("movies.pkl exists:", os.path.exists("models/movies.pkl"))


    movies = pickle.load(open("models/movies.pkl", "rb"))
    similarity = pickle.load(open("models/similarity.pkl", "rb"))

    movie_list = movies["title"].tolist()

    search = st.text_input(
        "🔍 Search Movie",
        placeholder="Type movie name..."
    )

    if search:
        filtered_movies = [
            movie for movie in movie_list
            if search.lower() in movie.lower()
        ]
    else:
        filtered_movies = movie_list

    if len(filtered_movies) == 0:
        st.warning("No matching movie found.")
        return

    selected_movie = st.selectbox(
        "Select Movie",
        filtered_movies
    )

    if st.button("🎬 Recommend"):

        movie_index = movies[movies["title"] == selected_movie].index[0]

        distances = similarity[movie_index]

        movie_list = sorted(
            list(enumerate(distances)),
            reverse=True,
            key=lambda x: x[1]
        )[1:6]

        st.subheader("Recommended Movies")

        for movie in movie_list:
            st.write("⭐", movies.iloc[movie[0]].title)