from flask import Flask, jsonify
from flask_cors import CORS
import pickle
import requests
import pandas as pd

app = Flask(__name__)
CORS(app)

movies = pickle.load(open("movies_list.pkl", 'rb'))
similarity = pickle.load(open("similarity.pkl", 'rb'))

API_KEY = "c7ec19ffdd3279641fb606d19ceb9bb1"

def fetch_poster(title):
    title = title.split('(')[0].strip()
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={title}"
    
    response = requests.get(url)
    data = response.json()

    if data['results']:
        poster_path = data['results'][0].get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

    return "https://via.placeholder.com/500x750?text=No+Image"

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distance = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in distance[1:6]:
        movie_id = movies.iloc[i[0]].id
        title = movies.iloc[i[0]].title

        recommendations.append({
            "title": title,
            "poster": fetch_poster(title)
        })

    return recommendations

@app.route("/recommend/<movie>")
def get_recommendations(movie):
    result = recommend(movie)
    return jsonify(result)

@app.route("/movies")
def get_movies():
    return jsonify(movies['title'].tolist())

if __name__ == "__main__":
    app.run(debug=True)