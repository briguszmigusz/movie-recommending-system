import streamlit as st
import pandas as pd
import re

# Page config
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide")

# Helper functions
def fix_title(title):
    """Convert 'Movie, The' back to 'The Movie'"""
    if pd.isna(title):
        return title
    
    match = re.match(r'^(.*),\s*(The|A|An|La|Le|Les|El|Los|Das|Der|Die)$', title, re.IGNORECASE)
    if match:
        return f"{match.group(2)} {match.group(1)}"
    return title

def parse_genres(genres_str):
    """Parse genres string into clean list, handles numpy array format"""
    if pd.isna(genres_str) or not genres_str:
        return []
    
    # Convert to string
    genres_str = str(genres_str).strip()
    
    # Remove brackets and quotes
    genres_str = genres_str.strip('[]').replace("'", "").replace('"', '')
    
    # Split by spaces (numpy array format)
    genres = [g.strip() for g in genres_str.split()]
    
    # Remove empty strings
    return [g for g in genres if g]

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("recommendations.csv", encoding='utf-8')
    df['title'] = df['title'].apply(fix_title)
    
    # Cap predictions at 5.00
    df['predicted_rating'] = df['predicted_rating'].clip(upper=5.00)
    
    return df

# Custom CSS
st.markdown("""
    <style>
    .movie-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 20px;
        color: white;
    }
    .movie-title {
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .movie-info {
        font-size: 18px;
        margin: 5px 0;
    }
    .center-title {
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Centered Title
st.markdown("<h1 class='center-title'>🎬 Movie Recommendation System</h1>", unsafe_allow_html=True)

try:
    recommendations = load_data()
    
    # Sidebar - User Selection
    st.sidebar.header("👤 Select User")
    user_ids = sorted(recommendations['userId'].unique())
    selected_user = st.sidebar.selectbox(
        "Choose a user ID:",
        user_ids,
        index=0
    )
    
    # Get user's recommendations
    user_recs = recommendations[recommendations['userId'] == selected_user].copy()
    user_recs = user_recs.sort_values('predicted_rating', ascending=False).head(10)
    
    
    # Sidebar - Statistics
    st.sidebar.markdown("---")
    st.sidebar.header("📊 Your 'Taste' Profile")
    
    avg_rating = user_recs['predicted_rating'].mean()
    st.sidebar.metric("⭐ Average Rating", f"{avg_rating:.2f}/5.00")
    
    # Genre distribution
    st.sidebar.markdown("---")
    st.sidebar.markdown("**🎭 Top Genres:**")
    all_genres = []
    for genres in user_recs['genres'].dropna():
        all_genres.extend(parse_genres(genres))
    
    if all_genres:
        genre_counts = pd.Series(all_genres).value_counts().head(5)
        for genre, count in genre_counts.items():
            st.sidebar.markdown(f"• **{genre}**: {count} movies")
    else:
        st.sidebar.text("No genre data")
    
    # Main content - Centered
    st.markdown("<h2 class='center-title'>🎯 Top 10 Recommendations for User {}</h2>".format(selected_user), unsafe_allow_html=True)
    st.markdown("<p class='center-title' style='color: #666;'>Movies you'll love based on your viewing history</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Display recommendations as cards
    for idx, (_, row) in enumerate(user_recs.iterrows(), 1):
        
        # Parse genres
        genres_list = parse_genres(row.get('genres'))
        genres_str = ", ".join(genres_list[:4]) if genres_list else "Unknown"
        
        year_str = f"({int(row['year'])})" if pd.notna(row.get('year')) else ""
        
        # Movie card HTML
        st.markdown(f"""
            <div class="movie-card">
                <div class="movie-title">#{idx}. {row['title']} {year_str}</div>
                <div class="movie-info">⭐ Predicted Rating: {row['predicted_rating']:.2f}/5.00</div>
                <div class="movie-info">🎭 Genres: {genres_str}</div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)

except FileNotFoundError:
    st.error("recommendations.csv not found!")
    st.info("Please make sure recommendations.csv is in the same folder as app.py")
except Exception as e:
    st.error(f"Error: {e}")
    import traceback
    st.code(traceback.format_exc())

# Centered Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p><strong>Built with Streamlit & Apache Spark ALS</strong></p>
        <p>MovieLens & TMDB Dataset 
    </div>
    """,
    unsafe_allow_html=True)