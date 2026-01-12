import json

def get_movies():
    """Load movies from JSON file and return as list of dictionaries."""
    with open('mydata.json', 'r') as f:
        return json.load(f)

def save_movies(movies):
    """Save movies list to JSON file."""
    with open('mydata.json', 'w') as f:
        json.dump(movies, f, indent=2, ensure_ascii=False)