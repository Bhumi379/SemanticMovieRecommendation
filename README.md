# 🎬 CineMatch — AI-Powered Movie Recommender

A content-based movie recommendation system that analyzes plot, genres, cast, crew & keywords across **4,800+ movies** to suggest your next favorite film. Built with a Netflix-inspired dark UI.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikit-learn&logoColor=white)
![TMDB](https://img.shields.io/badge/TMDB-API-01D277?logo=themoviedatabase&logoColor=white)

---

## ✨ Features

- **🤖 AI-Powered Recommendations** — Uses cosine similarity on a Bag-of-Words model to find the 10 most similar movies
- **🔍 Smart Search with Fuzzy Matching** — Type any movie name; rapidfuzz finds the closest matches even with typos
- **🎨 Netflix-Inspired Dark UI** — Animated hero section, floating particles, 3D hover card effects, and gradient styling
- **🖼️ Movie Posters** — Fetches high-quality posters from the TMDB API in real time
- **⚡ Cached API Calls** — Poster results are cached for 1 hour to minimize API usage and speed up repeated searches
- **❌ Graceful Error Handling** — Shows friendly messages with popular suggestions when a movie isn't found

---

## 🛠️ Tech Stack

| Layer       | Technology                              |
|-------------|----------------------------------------|
| Frontend    | Streamlit, Custom CSS (animations, 3D) |
| ML Model    | scikit-learn (CountVectorizer + Cosine Similarity) |
| Search      | rapidfuzz (fuzzy string matching)      |
| API         | TMDB (The Movie Database) API          |
| Data        | TMDB 5000 Movies & Credits dataset     |
| Language    | Python 3.10+                           |

---

## 📁 Project Structure

```
Movie Recommender/
├── .streamlit/
│   └── config.toml          # Streamlit theme config (dark mode)
├── app.py                   # Main Streamlit application
├── model_build.py           # ML model training script
├── movies.pkl               # Preprocessed movie data (title, tags, movie_id)
├── similarity.pkl           # Precomputed cosine similarity matrix
├── tmdb_5000_movies.csv     # Raw movies dataset
├── tmdb_5000_credits.csv    # Raw credits dataset
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A free [TMDB API key](https://www.themoviedb.org/settings/api)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/movie-recommender.git
cd movie-recommender

# Create a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install streamlit pandas scikit-learn requests rapidfuzz
```

### Configuration

Add your TMDB API key in `app.py`:

```python
API_KEY = "your_tmdb_api_key_here"
```

### Run the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## 🧠 How It Works

1. **Data Preprocessing** (`model_build.py`)
   - Merges the TMDB movies and credits datasets
   - Extracts genres, keywords, top 3 cast members, and director
   - Combines all text features into a single `tags` column

2. **Model Training**
   - Converts tags into numerical vectors using `CountVectorizer` (5,000 features)
   - Computes pairwise **cosine similarity** between all movie vectors
   - Saves the processed data and similarity matrix as `.pkl` files

3. **Recommendation** (`app.py`)
   - Looks up the selected movie in the similarity matrix
   - Returns the top 10 most similar movies
   - Fetches posters from TMDB API for visual display

4. **Fuzzy Search**
   - Uses `rapidfuzz.fuzz.WRatio` for intelligent string matching
   - Handles typos, partial names, and case differences

---

## 📸 Screenshots

> *Add screenshots of your app here*

| Hero Section | Search Results |
|:---:|:---:|
| ![Hero](screenshots/hero.png) | ![Results](screenshots/results.png) |

---

## 🔮 Future Improvements

- [ ] Add movie trailers (YouTube embed)
- [ ] Show movie details (rating, release year, overview) on click
- [ ] Add genre-based filtering
- [ ] User login and watchlist/favorites
- [ ] Deploy on Streamlit Cloud or Render

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- [TMDB](https://www.themoviedb.org/) for the movie data and poster API
- [Streamlit](https://streamlit.io/) for the web framework
- [TMDB 5000 Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) from Kaggle

---

<p align="center">
  Made with ❤️ using Python & Streamlit
</p>
