import os
import io

import joblib
import requests
import streamlit as st
from PIL import Image, ImageDraw

# ---------------- CONFIG ----------------
# Behtar hai API key environment variable me rakho:
#   Windows (cmd):  set TMDB_API_KEY=your_key
#   Linux/Mac:      export TMDB_API_KEY=your_key
TMDB_API_KEY = os.getenv("TMDB_API_KEY", "8265bd1679663a7ea12ac168da84d2e8")
IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
TIMEOUT = 6  # seconds


# ---------------- HELPERS ----------------
def placeholder_image():
    """Poster na mile to ye local placeholder dikhega (internet ki zaroorat nahi)."""
    img = Image.new("RGB", (500, 750), color=(40, 40, 40))
    draw = ImageDraw.Draw(img)
    draw.text((170, 365), "No Poster Available", fill=(200, 200, 200))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    """TMDB se poster URL laata hai. Fail hone par None return karta hai."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    params = {"api_key": TMDB_API_KEY, "language": "en-US"}
    try:
        response = requests.get(url, params=params, timeout=TIMEOUT)
        response.raise_for_status()
        poster_path = response.json().get("poster_path")
        if poster_path:
            return IMAGE_BASE + poster_path
    except requests.exceptions.RequestException:
        pass
    return None


def recommend(movie):
    index = movies[movies["title"] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1]
    )
    names, posters = [], []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        posters.append(fetch_poster(int(movie_id)))
        names.append(movies.iloc[i[0]].title)
    return names, posters


@st.cache_resource
def load_data():
    return joblib.load("movie_list.pkl"), joblib.load("similarity.pkl")


# ---------------- UI ----------------
st.header("Movie Recommender System")
movies, similarity = load_data()

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown", movies["title"].values
)

if st.button("Show Recommendation"):
    names, posters = recommend(selected_movie)

    if all(p is None for p in posters):
        st.warning(
            "TMDB se posters load nahi ho paye. Aapka ISP TMDB ko block kar raha ho sakta hai. "
            "DNS ko 8.8.8.8 / 1.1.1.1 par set karo ya VPN use karo."
        )

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster if poster else placeholder_image())