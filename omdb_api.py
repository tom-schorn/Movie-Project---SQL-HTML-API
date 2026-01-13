#http://www.omdbapi.com/?i=tt3896198&apikey=47082bc4
import requests

def get_movie_data(title):
    api_key = "47082bc4"
    url = f"http://www.omdbapi.com/?t={title}&apikey={api_key}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data['Response'] == 'True':
            return {
                'title': data['Title'],
                'year': int(data['Year']),
                'rating': float(data['imdbRating']),
                'img_url': data['Poster']
            }
    return None