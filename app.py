import streamlit as st
import pickle

# Load saved data
movies = pickle.load(open('C:/Users/kjkom/OneDrive/Desktop/python/datascience/MovieRec/artifacts/movie_list.pkl', 'rb'))
similarity = pickle.load(open('C:/Users/kjkom/OneDrive/Desktop/python/datascience/MovieRec/artifacts/similarity.pkl', 'rb'))

# Helper function to get movie recommendations
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movies = []
    for i in distances[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

# Streamlit UI
st.set_page_config(page_title="Movie Recommender", layout="centered")

st.title('🎬 Movie Recommender System')

selected_movie = st.selectbox(
    "Choose a movie you like",
    movies['title'].values
)

if st.button('Show Recommendations'):
    recommendations = recommend(selected_movie)
    st.subheader("Recommended Movies:")
    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")
