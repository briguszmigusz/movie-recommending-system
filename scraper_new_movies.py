import requests
import pandas as pd
import time
import json

API_KEY = "23bf05f92b602a17519a9be29b64fe3d"

START_YEAR = 2000
END_YEAR = 2026
MOVIES_PER_YEAR = 200

print("Starting scraper")

all_movies = []
request_count = 0 # track requests for rate limiting

for year in range(START_YEAR, END_YEAR + 1):
    print(f"Getting movies from {year}...")
    
    # Fetch multiple pages to get 200 movies
    movies_this_year = []
    pages_needed = (MOVIES_PER_YEAR + 19) // 20  # 10 pages for 200 movies
    
    for page in range(1, pages_needed + 1):
        url = "https://api.themoviedb.org/3/discover/movie"
        params = {
            'api_key': API_KEY,
            'primary_release_year': year,
            'sort_by': 'popularity.desc',
            'vote_count.gte': 10,
            'page': page}
        
        response = requests.get(url, params=params)
        data = response.json()
        
        if 'results' in data:
            movies_this_year.extend(data['results'])
        
        if len(movies_this_year) >= MOVIES_PER_YEAR:
            break
    
    movies_this_year = movies_this_year[:MOVIES_PER_YEAR]
    print(f"  Found {len(movies_this_year)} movies from {year}")
    
    # Get details for each movie
    for movie in movies_this_year:
        movie_id = movie['id']
        
        details_url = f"https://api.themoviedb.org/3/movie/{movie_id}"
        details_params = {
            'api_key': API_KEY,
            'append_to_response': 'credits'}
        
        details = requests.get(details_url, params=details_params).json()
        
        # Get director
        director = "Unknown"
        for person in details.get('credits', {}).get('crew', []):
            if person['job'] == 'Director':
                director = person['name']
                break
        
        # Get top 3 cast
        cast_list = []
        for actor in details.get('credits', {}).get('cast', [])[:3]:
            cast_list.append(actor['name'])
        cast_names = ", ".join(cast_list) if cast_list else "Unknown"
        
        # Get genres
        genres = []
        for genre in details.get('genres', []):
            genres.append(genre['name'])
        genres_text = ", ".join(genres) if genres else "Unknown"
        
        # Save movie data
        movie_data = {
            'title': details.get('title', 'Unknown'),
            'year': year,
            'director': director,
            'cast': cast_names,
            'rating': details.get('vote_average', 0),
            'votes': details.get('vote_count', 0),
            'budget': details.get('budget', 0),
            'revenue': details.get('revenue', 0),
            'runtime': details.get('runtime', 0),
            'genres': genres_text,
            'overview': details.get('overview', '')[:200],
            'poster_url': f"https://image.tmdb.org/t/p/w500{details['poster_path']}" if details.get('poster_path') else None,
            'imdb_id': details.get('imdb_id', None)
        }
        
        all_movies.append(movie_data)
        if request_count % 4 == 0:
            time.sleep(1)
    
    print(f"  Scraped {len(movies_this_year)} movies from {year} (Total: {len(all_movies)})")

# Save results
print(f"\nSaving {len(all_movies)} movies...")

with open('database.json', 'w') as f:
    json.dump(all_movies, f, indent=2)

df = pd.DataFrame(all_movies)
df.to_csv('database.csv', index=False)

print("Done!")
print(f"Total movies: {len(all_movies)}")