# 🎬 Movie Recommender

A Netflix-inspired **Movie Recommendation Web Application** built with Python and Streamlit using precomputed cosine similarity (`movie_list.pkl` and `similarity.pkl`).

## Project Structure

```text
movie recommendation system/
├── .streamlit/
│   └── config.toml          # Dark Netflix-inspired Streamlit theme
├── app.py                   # Complete Streamlit web application
├── movie_list.pkl           # Preprocessed TMDB 5000 movie DataFrame (4,806 rows)
├── similarity.pkl           # Precomputed 4806 x 4806 cosine similarity matrix
├── requirements.txt         # Python dependencies
└── README.md                # Setup and usage guide
```

## Dataset Inspection Notes

- `movie_list.pkl` contains **4,806 movies** with columns: `movie_id` (`int64`), `title` (`object`), and `tag` (`object`).
- `similarity.pkl` is a `(4806, 4806)` `float64` NumPy cosine similarity matrix aligned positionally (`0..4805`).
- Because `movie_list.pkl` does **not** include pre-stored poster URLs, `app.py`:
  1. Uses the `movie_id` (TMDB ID) with the **TMDB v3 API** (`https://api.themoviedb.org/3/movie/{movie_id}`) to fetch live posters and movie metadata whenever a `TMDB_API_KEY` is provided.
  2. Automatically renders crisp, locally generated dark Netflix-style poster cards via Pillow when running offline or without an API key—no placeholder/invented URLs.

## Setup & Run

1. Install dependencies (if not already installed):

   ```bash
   pip install -r requirements.txt
   ```

2. *(Optional)* Set a TMDB v3 API key to load live movie posters, ratings, and plot overviews (you can also paste it directly inside the app's **⚙️ Posters** popover):

   ```powershell
   $env:TMDB_API_KEY="your_tmdb_api_key_here"
   ```

3. Run the Streamlit app from the `movie recommendation system` directory:

   ```bash
   streamlit run app.py
   ```
