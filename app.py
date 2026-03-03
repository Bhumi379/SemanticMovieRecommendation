import streamlit as st
import pickle
import pandas as pd
import requests
import time
from rapidfuzz import fuzz, process

# Load model and data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movie_titles = movies['title'].tolist()

# Page configuration
st.set_page_config(page_title="🎬 CineMatch", page_icon="🎬", layout="wide")

# ── Full CSS ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* ===== Global ===== */
* { font-family: 'Inter', sans-serif !important; }

.stApp {
    background: #0a0a0f !important;
    color: #e5e5e5 !important;
}

#MainMenu, footer, header, .stDeployButton { display: none !important; visibility: hidden !important; }

/* ===== Force dark theme on ALL Streamlit inputs ===== */
input, textarea, select, [data-baseweb] {
    color: #e5e5e5 !important;
}

/* Text input */
div[data-testid="stTextInput"] label { display: none !important; }
div[data-testid="stTextInput"] input {
    background: #1a1a2e !important;
    border: 2px solid rgba(229,9,20,0.3) !important;
    border-radius: 16px !important;
    color: #ffffff !important;
    font-size: 17px !important;
    padding: 18px 24px !important;
    caret-color: #e50914 !important;
    transition: all 0.3s ease !important;
}
div[data-testid="stTextInput"] input:focus {
    border-color: #e50914 !important;
    box-shadow: 0 0 20px rgba(229,9,20,0.25), 0 0 0 3px rgba(229,9,20,0.1) !important;
    background: #1e1e35 !important;
}
div[data-testid="stTextInput"] input::placeholder {
    color: #666 !important;
}

/* Selectbox */
div[data-testid="stSelectbox"] label {
    color: #aaa !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 1.5px !important;
}
div[data-testid="stSelectbox"] [data-baseweb="select"] {
    background: #1a1a2e !important;
    border: 2px solid rgba(229,9,20,0.2) !important;
    border-radius: 12px !important;
}
div[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #e5e5e5 !important;
}
/* Selectbox dropdown menu */
[data-baseweb="popover"], [data-baseweb="menu"], ul[role="listbox"] {
    background: #1a1a2e !important;
    border: 1px solid rgba(229,9,20,0.3) !important;
}
li[role="option"] {
    color: #e5e5e5 !important;
    background: #1a1a2e !important;
}
li[role="option"]:hover, li[role="option"][aria-selected="true"] {
    background: rgba(229,9,20,0.15) !important;
    color: #fff !important;
}

/* Button */
div.stButton > button {
    background: linear-gradient(135deg, #e50914, #b20710) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 14px 50px !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
    box-shadow: 0 4px 15px rgba(229,9,20,0.3) !important;
}
div.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 8px 30px rgba(229,9,20,0.5) !important;
}
div.stButton > button:active {
    transform: translateY(-1px) !important;
}

/* ===== Hero ===== */
.hero {
    background: linear-gradient(135deg, rgba(229,9,20,0.12) 0%, rgba(10,10,15,0.98) 50%, rgba(79,70,229,0.08) 100%);
    border-radius: 24px;
    padding: 60px 50px 50px;
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.05);
    box-shadow: 0 20px 60px rgba(0,0,0,0.5);
}
.hero::before {
    content: '';
    position: absolute;
    top: -100px;
    right: -100px;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(229,9,20,0.15) 0%, transparent 70%);
    border-radius: 50%;
    animation: float 6s ease-in-out infinite;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -150px;
    left: -100px;
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, rgba(79,70,229,0.1) 0%, transparent 70%);
    border-radius: 50%;
    animation: float 8s ease-in-out infinite reverse;
}
@keyframes float {
    0%, 100% { transform: translate(0, 0) scale(1); }
    33% { transform: translate(30px, -20px) scale(1.05); }
    66% { transform: translate(-20px, 15px) scale(0.95); }
}

/* Floating particles */
.particles {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    overflow: hidden;
    z-index: 0;
}
.particle {
    position: absolute;
    background: rgba(229,9,20,0.3);
    border-radius: 50%;
    animation: rise linear infinite;
}
.particle:nth-child(1) { width: 4px; height: 4px; left: 10%; animation-duration: 8s; animation-delay: 0s; }
.particle:nth-child(2) { width: 6px; height: 6px; left: 25%; animation-duration: 12s; animation-delay: 2s; }
.particle:nth-child(3) { width: 3px; height: 3px; left: 45%; animation-duration: 10s; animation-delay: 4s; }
.particle:nth-child(4) { width: 5px; height: 5px; left: 65%; animation-duration: 9s; animation-delay: 1s; }
.particle:nth-child(5) { width: 4px; height: 4px; left: 80%; animation-duration: 11s; animation-delay: 3s; }
.particle:nth-child(6) { width: 3px; height: 3px; left: 90%; animation-duration: 7s; animation-delay: 5s; }
@keyframes rise {
    0% { bottom: -10px; opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 1; }
    100% { bottom: 100%; opacity: 0; transform: translateX(20px); }
}

.hero-content { position: relative; z-index: 1; }
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #e50914, #b20710);
    color: white;
    padding: 6px 18px;
    border-radius: 25px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 20px;
    box-shadow: 0 4px 15px rgba(229,9,20,0.4);
    animation: glow 2s ease-in-out infinite alternate;
}
@keyframes glow {
    from { box-shadow: 0 4px 15px rgba(229,9,20,0.4); }
    to { box-shadow: 0 4px 25px rgba(229,9,20,0.7); }
}
.hero-title {
    font-size: 56px;
    font-weight: 900;
    background: linear-gradient(135deg, #ffffff 0%, #e5e5e5 50%, #aaa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.1;
    margin-bottom: 16px;
    letter-spacing: -1px;
}
.hero-sub {
    font-size: 17px;
    color: #777;
    max-width: 500px;
    line-height: 1.7;
}
.stats-row {
    display: flex;
    gap: 50px;
    margin-top: 35px;
}
.stat-item { text-align: center; }
.stat-number {
    font-size: 30px;
    font-weight: 900;
    background: linear-gradient(135deg, #e50914, #ff6b6b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.stat-label {
    font-size: 11px;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-top: 4px;
}

/* ===== Search Label ===== */
.search-label {
    color: #888;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 10px;
    letter-spacing: 0.5px;
}
.search-icon {
    font-size: 20px;
    margin-right: 8px;
}

/* ===== Result Header ===== */
.result-header {
    text-align: center;
    margin: 15px 0 5px;
    padding: 30px;
    background: linear-gradient(135deg, rgba(229,9,20,0.05), transparent, rgba(79,70,229,0.05));
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.03);
}
.result-label {
    color: #555;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 3px;
    font-weight: 600;
}
.result-title {
    font-size: 36px;
    font-weight: 900;
    background: linear-gradient(135deg, #e50914, #ff6b6b, #e50914);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s linear infinite;
    margin-top: 10px;
}
@keyframes shimmer {
    to { background-position: 200% center; }
}

/* ===== Section Title ===== */
.section-title {
    font-size: 24px;
    font-weight: 700;
    color: #fff;
    margin: 30px 0 20px;
    display: flex;
    align-items: center;
    gap: 14px;
}
.section-title .bar {
    width: 4px;
    height: 28px;
    background: linear-gradient(to bottom, #e50914, #ff6b6b);
    border-radius: 2px;
    display: inline-block;
}

/* ===== Movie Card (3D perspective) ===== */
.card-wrapper {
    perspective: 1000px;
    margin-bottom: 15px;
}
.movie-card {
    background: linear-gradient(145deg, #16162a, #0e0e1a);
    border-radius: 16px;
    overflow: hidden;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    border: 1px solid rgba(255,255,255,0.05);
    position: relative;
    transform-style: preserve-3d;
    cursor: pointer;
}
.movie-card:hover {
    transform: translateY(-15px) rotateX(5deg) scale(1.05);
    box-shadow:
        0 30px 60px rgba(0,0,0,0.4),
        0 0 30px rgba(229,9,20,0.15),
        inset 0 0 0 1px rgba(229,9,20,0.3);
}
.movie-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: linear-gradient(
        135deg,
        rgba(255,255,255,0.1) 0%,
        transparent 40%,
        transparent 60%,
        rgba(255,255,255,0.05) 100%
    );
    opacity: 0;
    transition: opacity 0.3s;
    pointer-events: none;
    border-radius: 16px;
}
.movie-card:hover::after { opacity: 1; }

.poster-glow {
    position: relative;
}
.poster-glow::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 80px;
    background: linear-gradient(transparent, #16162a);
    pointer-events: none;
}

.movie-name {
    font-size: 13px;
    font-weight: 600;
    color: #e5e5e5;
    padding: 12px 14px;
    text-align: center;
    line-height: 1.4;
    min-height: 55px;
    display: flex;
    align-items: center;
    justify-content: center;
}

/* Rank badge */
.rank-badge {
    position: absolute;
    top: 10px;
    left: 10px;
    background: linear-gradient(135deg, #e50914, #b20710);
    color: white;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 800;
    z-index: 2;
    box-shadow: 0 4px 12px rgba(229,9,20,0.4);
}

/* ===== Error Box ===== */
.error-box {
    background: linear-gradient(135deg, rgba(229,9,20,0.08), rgba(229,9,20,0.03));
    border: 1px solid rgba(229,9,20,0.2);
    border-radius: 20px;
    padding: 40px;
    text-align: center;
    margin: 30px 0;
}
.error-box .icon { font-size: 50px; margin-bottom: 15px; }
.error-box h3 { color: #e50914; margin-bottom: 12px; font-size: 24px; }
.error-box p { color: #777; font-size: 15px; line-height: 1.6; }

.suggestion-chip {
    display: inline-block;
    background: rgba(229,9,20,0.08);
    border: 1px solid rgba(229,9,20,0.2);
    color: #ccc;
    padding: 10px 22px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 500;
    margin: 5px;
    transition: all 0.3s;
}
.suggestion-chip:hover {
    background: rgba(229,9,20,0.2);
    border-color: #e50914;
    color: #fff;
    transform: translateY(-2px);
}

/* ===== Footer ===== */
.app-footer {
    text-align: center;
    padding: 50px 0 25px;
    color: #333;
    font-size: 13px;
    border-top: 1px solid rgba(255,255,255,0.04);
    margin-top: 60px;
}
.app-footer a {
    color: #e50914;
    text-decoration: none;
}

/* ===== Scrollbar ===== */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #e50914; border-radius: 3px; }

/* ===== Style st.image poster elements ===== */
div[data-testid="stImage"] {
    background: linear-gradient(145deg, #16162a, #0e0e1a);
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.05);
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    cursor: pointer;
}
div[data-testid="stImage"]:hover {
    transform: translateY(-12px) scale(1.04);
    box-shadow:
        0 25px 50px rgba(0,0,0,0.5),
        0 0 25px rgba(229,9,20,0.2),
        inset 0 0 0 1px rgba(229,9,20,0.3);
}
div[data-testid="stImage"] img {
    border-radius: 16px;
    transition: transform 0.4s ease;
}
div[data-testid="stImage"]:hover img {
    transform: scale(1.05);
}

/* ===== Sidebar dark styling ===== */
section[data-testid="stSidebar"] {
    background: #0e0e18 !important;
    border-right: 1px solid rgba(255,255,255,0.05) !important;
}
section[data-testid="stSidebar"] * {
    color: #e5e5e5 !important;
}
section[data-testid="stSidebar"] input {
    background: #1a1a2e !important;
    border: 1px solid rgba(229,9,20,0.2) !important;
    border-radius: 10px !important;
    color: #e5e5e5 !important;
}

/* ===== Row separator ===== */
.row-sep { margin-top: 25px; }

/* ===== Loading animation ===== */
.loading-text {
    text-align: center;
    color: #888;
    font-size: 16px;
    padding: 40px;
    animation: pulse-text 1.5s ease-in-out infinite;
}
@keyframes pulse-text {
    0%, 100% { opacity: 0.5; }
    50% { opacity: 1; }
}
</style>
""", unsafe_allow_html=True)

PLACEHOLDER_POSTER = "https://via.placeholder.com/300x450/1a1a2e/555555?text=No+Poster"
API_KEY = "4f30266c0459aef041f63f62cc706e2a"


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_poster(movie_id):
    """Fetch movie poster URL from TMDB API."""
    url = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US".format(movie_id, API_KEY)
    for _ in range(3):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 401:
                return PLACEHOLDER_POSTER
            response.raise_for_status()
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
            return PLACEHOLDER_POSTER
        except requests.exceptions.RequestException:
            time.sleep(0.5)
    return PLACEHOLDER_POSTER


def recommend(movie):
    """Get top 10 similar movies."""
    index = movies[movies['title'] == movie].index[0]
    distances = similarity[index]
    recommended = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:11]
    names = []
    posters = []
    for i in recommended:
        mid = movies.iloc[i[0]].movie_id
        names.append(movies.iloc[i[0]].title)
        posters.append(fetch_poster(mid))
    return names, posters


def fuzzy_search(query, max_results=8):
    """Fuzzy search movie titles."""
    if not query or len(query) < 2:
        return []
    results = process.extract(query, movie_titles, scorer=fuzz.WRatio, limit=max_results)
    return [r[0] for r in results if r[1] > 50]


# ══════════════════════════════════════════════════════════
# HERO SECTION
# ══════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
    <div class="particles">
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
        <div class="particle"></div>
    </div>
    <div class="hero-content">
        <div class="hero-badge">🎬 AI-POWERED ENGINE</div>
        <div class="hero-title">CineMatch</div>
        <div class="hero-sub">
            Discover your next favorite movie. Our AI analyzes plot, cast, genre 
            &amp; keywords across 4,800+ films to find your perfect match.
        </div>
        <div class="stats-row">
            <div class="stat-item">
                <div class="stat-number">4,800+</div>
                <div class="stat-label">Movies</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">AI</div>
                <div class="stat-label">Powered</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">10</div>
                <div class="stat-label">Per Search</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# SEARCH
# ══════════════════════════════════════════════════════════
st.markdown('<p class="search-label"><span class="search-icon">🔍</span>Search for a movie</p>', unsafe_allow_html=True)

search_query = st.text_input(
    "search",
    placeholder="Type a movie name... (e.g. Avatar, Inception, Titanic)",
    key="movie_search",
    label_visibility="collapsed",
)

selected_movie = None

if search_query:
    # 1) Exact match
    exact = movies[movies['title'].str.lower() == search_query.lower()]
    if not exact.empty:
        selected_movie = exact.iloc[0]['title']
    else:
        # 2) Fuzzy matches
        suggestions = fuzzy_search(search_query)
        if suggestions:
            selected_movie = st.selectbox(
                "🎯 Did you mean one of these?",
                suggestions,
                key="suggestion_select",
            )
        else:
            # 3) Not found
            st.markdown("""
            <div class="error-box">
                <div class="icon">🎬</div>
                <h3>Movie Not Found</h3>
                <p>We couldn't find "<strong>{}</strong>" in our database.<br>
                Check the spelling or try a different title.</p>
            </div>
            """.format(search_query), unsafe_allow_html=True)

            popular = ["Avatar", "Inception", "The Dark Knight", "Titanic",
                        "Interstellar", "The Matrix", "Iron Man", "Toy Story"]
            chips = "".join('<span class="suggestion-chip">{}</span>'.format(m) for m in popular)
            st.markdown(
                '<div style="text-align:center; margin-top:10px;">'
                '<p style="color:#555; font-size:13px; margin-bottom:10px;">Try one of these popular titles:</p>'
                '{}</div>'.format(chips),
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════
# RECOMMENDATIONS
# ══════════════════════════════════════════════════════════
if selected_movie:
    st.markdown("""
    <div class="result-header">
        <div class="result-label">Recommendations For</div>
        <div class="result-title">{}</div>
    </div>
    """.format(selected_movie), unsafe_allow_html=True)

    with st.spinner("🎬 Finding the best matches..."):
        names, posters = recommend(selected_movie)

    # Row 1 label
    st.markdown(
        '<div class="section-title"><span class="bar"></span>Top Picks For You</div>',
        unsafe_allow_html=True,
    )

    # Row 1 - movies 1-5
    cols = st.columns(5, gap="medium")
    for i, col in enumerate(cols):
        with col:
            rank = i + 1
            st.image(posters[i], use_container_width=True)
            st.markdown(
                '<div class="movie-name">{}. {}</div>'.format(rank, names[i]),
                unsafe_allow_html=True,
            )

    # Row 2 label
    st.markdown(
        '<div class="row-sep"></div>'
        '<div class="section-title"><span class="bar"></span>More Like This</div>',
        unsafe_allow_html=True,
    )

    # Row 2 - movies 6-10
    cols2 = st.columns(5, gap="medium")
    for i, col in enumerate(cols2):
        idx = i + 5
        rank = idx + 1
        with col:
            st.image(posters[idx], use_container_width=True)
            st.markdown(
                '<div class="movie-name">{}. {}</div>'.format(rank, names[idx]),
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════
st.markdown("""
<div class="app-footer">
    <p>🎬 <strong>CineMatch</strong> &mdash; AI-Powered Movie Recommendations</p>
    <p style="margin-top:5px;">Built with Streamlit &bull; Data from TMDB</p>
</div>
""", unsafe_allow_html=True)
