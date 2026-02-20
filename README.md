# 🎬 Movie Recommendation System

A personalized movie recommendation engine built using Apache Spark ALS (Alternating Least Squares) collaborative filtering with a complete data lakehouse architecture.


---

## 🎯 Overview

This project implements a **personalized movie recommendation system** that predicts which movies users will enjoy based on their historical rating patterns. Using collaborative filtering with Apache Spark's ALS algorithm, the system analyzes 100,000+ user ratings to generate top-10 movie recommendations for each user.

**Key Achievement:** Built a complete end-to-end ML pipeline from data ingestion to deployment with a user-friendly Streamlit interface.

---

## ✨ Features

- ✅ **Personalized Recommendations**: Each user receives unique recommendations based on their taste
- ✅ **Scalable Architecture**: Medallion architecture (Bronze → Silver → Gold) for data processing
- ✅ **Complete Pipeline Notebooks**: 3 Databricks notebooks for Bronze, Silver, and Gold layers
- ✅ **Web Scraping**: Automated data collection from TMDB API for 5,900+ movies
- ✅ **Interactive UI**: Clean Streamlit web application for exploring recommendations
- ✅ **Automated Pipeline**: Databricks workflow orchestrating the entire ETL + ML process

---
## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **Big Data Processing** | Apache Spark (PySpark), Delta Lake |
| **Cloud Platform** | Databricks (Free Edition) |
| **Machine Learning** | Spark MLlib (ALS Algorithm) |
| **Data Sources** | MovieLens Dataset, TMDB API |
| **Web Scraping** | Python `requests`, `pandas` |
| **UI/Deployment** | Streamlit |
| **Workflow Orchestration** | Databricks Workflows |
| **Languages** | Python, SQL |

### Prerequisites
- Python 3.8+
- Databricks account (Free Edition)
- TMDB API key (free)

---
## 🚀 Quick Start
```bash
# Clone repository
git clone https://github.com/briguszmigusz/movie-recommending-system.git
cd movie-recommending-system

# Install dependencies
pip install -r requirements.txt

# Run Streamlit app
streamlit run app.py
```

Open browser at `http://localhost:8501` to view recommendations!
---

## 📊 Data Pipeline

### Phase 1: Data Collection
- **Web Scraping**: Collected metadata for 5,900 movies from TMDB API
  - Modern movies (2000-2026): 5,400 movies
  - Classic movies (pre-2000): 500 movies
- **MovieLens Dataset**: Downloaded ratings and movie catalog
  - 100,836 user ratings
  - 9,742 movies
  - 610 users

### Phase 2: Data Cleaning (Silver Layer)
- Removed duplicate ratings
- Parsed genres from pipe-separated strings to arrays
- Cleaned movie titles (moved articles: "Movie, The" → "The Movie")
- Joined MovieLens with TMDB data using IMDB IDs
- Handled null values and invalid data types

### Phase 3: Business Layer (Gold Layer)
- Created user segmentation (Power/Active/Casual users)
- Built partitioned fact table for optimized queries
- Generated ALS training view with quality filters

---

## 🤖 Machine Learning Model

### Algorithm: Alternating Least Squares (ALS)

**Why ALS?**
- Scalable for large datasets (100K+ ratings)
- Handles sparse matrices efficiently
- Industry standard (used by Netflix, Spotify)

### Model Configuration
```python
ALS(
    maxIter=10,              # Training iterations
    regParam=0.1,            # Regularization (prevent overfitting)
    userCol="userId",
    itemCol="movieId",
    ratingCol="rating",
    coldStartStrategy="drop", # Handle new users/movies
    nonnegative=True         # Ratings can't be negative
)
```

### Training Process
1. Split data: 80% training, 20% testing
2. Train ALS model on historical ratings
3. Generate predictions for all user-movie pairs
4. Select top 10 highest predictions per user

### Model Performance
- **RMSE**: 0.88
- **Interpretation**: Predictions are off by ~0.88 stars on average
- **Training size**: 80,668 ratings
- **Test size**: 20,168 ratings

---

## 🎬 Streamlit Application

### Features
- **User Selection**: Dropdown to select any user ID
- **Top 10 Recommendations**: Personalized movie list with predicted ratings
- **User Profile**: Shows average rating and favorite genres
- **Clean UI**: Gradient cards, centered layout, responsive design

### Screenshots

**Interface:**
![interface](interface.png)



---
##  Acknowledgments
### This project is for educational purposes. 
It was created during the AI Bootcamp at __BeCode.org.__ <br>
Feel free to reach out or connect with me on [LinkedIn](https://www.linkedin.com/in/brigi-bodi/)!

**Data Sources:**
- MovieLens: [GroupLens Research](https://grouplens.org/datasets/movielens/)
- TMDB: [The Movie Database](https://www.themoviedb.org/)

---
