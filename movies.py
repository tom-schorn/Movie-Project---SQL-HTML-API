import statistics
import random

import movies_storage_sql as storage
import omdb_api as api

def get_valid_movie_title(prompt):
    """Get a valid movie title from user input (not empty)."""
    while True:
        try:
            title = input(prompt).strip()
            if title:
                if api.get_movie_data(title) is not None:
                    return title
                else:   
                    print("Movie not found in OMDB API. Please try again.")
                return title
            else:
                print("Movie title cannot be empty. Please try again.")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return None


def get_valid_rating(prompt):
    """Get a valid rating between 0.0 and 10.0 from user input."""
    while True:
        try:
            rating = float(input(prompt))
            if 0.0 <= rating <= 10.0:
                return rating
            else:
                print("Rating must be between 0.0 and 10.0. Please try again.")
        except ValueError:
            print("Please enter a valid number for the rating.")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return None


def get_valid_year(prompt):
    """Get a valid year from user input."""
    while True:
        try:
            year = int(input(prompt))
            if 1800 <= year <= 2030:
                return year
            else:
                print("Please enter a realistic year (1800-2030).")
        except ValueError:
            print("Please enter a valid year (numbers only).")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return None


def get_valid_menu_choice():
    """Get a valid menu choice from user input."""
    while True:
        try:
            choice = input("Enter choice (1-9): ").strip()
            if choice == "":
                return None

            choice_int = int(choice)
            if 1 <= choice_int <= 9:
                return choice_int
            else:
                print("Please enter a number between 1 and 9.")
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            return None


def list_movies():
    """Display all movies with their ratings and release years."""
    movie_dict = storage.list_movies()
    print(f"{len(movie_dict)} movies in total")
    for movie, values in movie_dict.items():
        print(f"{movie}: {values['rating']} ({values['year']})")


def add_movie():
    """Add a new movie to the database with user input."""
    movie_name = get_valid_movie_title("Type the Moviename to add: ")
    if movie_name is None:
        return

    # Check if movie already exists in database
    movie_dict = storage.list_movies()
    if movie_name in movie_dict or any(title.lower() == movie_name.lower() for title in movie_dict.keys()):
        print("The Movie already exists.")
        return

    # Add movie to database using storage layer
    movie_data = api.get_movie_data(movie_name)
    if movie_data:
        storage.add_movie(movie_name, movie_data['year'], movie_data['rating'], movie_data['img_url'])
    else:
        print("Failed to retrieve movie data from OMDB API.")


def del_movie():
    """Delete a movie from the database by name."""
    req_movie = get_valid_movie_title("Type the Moviename: ")
    if req_movie is None:
        return

    # Check if movie exists in database
    movie_dict = storage.list_movies()
    movie_found = None
    for title in movie_dict.keys():
        if title.lower() == req_movie.lower():
            movie_found = title
            break

    if movie_found:
        storage.delete_movie(movie_found)
    else:
        print("The Movie doesn't exist")


def update_rating():
    """Update the rating of an existing movie in the database."""
    req_movie = get_valid_movie_title("Type the Moviename: ")
    if req_movie is None:
        return

    # Check if movie exists in database
    movie_dict = storage.list_movies()
    movie_found = None
    for title in movie_dict.keys():
        if title.lower() == req_movie.lower():
            movie_found = title
            break

    if movie_found:
        new_movie_rating = get_valid_rating("Type the Ranking between 0.0-10.0: ")
        if new_movie_rating is None:
            return

        storage.update_movie(movie_found, new_movie_rating)
    else:
        print("The Movie doesn't exist")


def search_best_movie(movie_list):
    """Find and return the movie with the highest rating."""
    if not movie_list:
        return "", 0

    best_movie = max(movie_list, key=lambda x: x['rating'])
    return best_movie['title'], best_movie['rating']


def search_worst_movie(movie_list):
    """Find and return the movie with the lowest rating."""
    if not movie_list:
        return "", 0

    worst_movie = min(movie_list, key=lambda x: x['rating'])
    return worst_movie['title'], worst_movie['rating']


def stats(movie_list):
    """Display statistical information about all movies."""
    if not movie_list:
        print("No movies available")
        return

    ratings = [movie['rating'] for movie in movie_list]
    print(f"Average rating: {sum(ratings) / len(ratings):.2f}")
    print(f"Median rating: {statistics.median(ratings)}")
    best_movie_name, best_movie_rating = search_best_movie(movie_list)
    print(f"Best movie: {best_movie_name}, {best_movie_rating}")
    worst_movie_name, worst_movie_rating = search_worst_movie(movie_list)
    print(f"Worst movie: {worst_movie_name}, {worst_movie_rating}")


def random_movie(movie_list):
    """Display a randomly selected movie from the list."""
    if movie_list:
        random_movie = random.choice(movie_list)
        print(f"{random_movie['title']}, {random_movie['rating']} ({random_movie['Year_of_release']})")
    else:
        print("No movies available")


def find_movie(movie_list):
    """Search for movies by name (partial match allowed)."""
    search_name = get_valid_movie_title("Type your moviename for search: ")
    if search_name is None:
        return

    found = False
    for movie in movie_list:
        if search_name.lower() in movie['title'].lower():
            print(f"{movie['title']}, {movie['rating']} ({movie['Year_of_release']})")
            found = True
    if not found:
        print("No movies found")


def sort_by_rating(movie_list):
    """Display movies sorted by rating in descending order."""
    sorted_movies = sorted(movie_list, key=lambda x: x['rating'], reverse=True)
    for movie in sorted_movies:
        print(f"{movie['title']}, {movie['rating']} ({movie['Year_of_release']})")

    """Display a bar chart of movie ratings."""
    if not movie_list:
        print("No movies available for histogram")
        return

    try:
        titles = [movie['title'] for movie in movie_list]
        ratings = [movie['rating'] for movie in movie_list]
        plot.figure(figsize=(12, 6))
        plot.bar(titles, ratings, color="r")
        plot.xticks(rotation=-90)
        plot.ylabel('Rating')
        plot.title('Movie Ratings')
        plot.tight_layout()
        plot.show()
    except Exception as e:
        print(f"Error displaying histogram: {e}")
def generate_website():
    """Generate HTML website with movies from the database."""
    # Öffne die Datei index_template.html und lese den Inhalt ein
    with open('index_template.html', 'r', encoding='utf-8') as file:
        html_content = file.read()

    # Ändere den Platzhalter __TEMPLATE_TITLE__ zu My Movie App
    html_content = html_content.replace('__TEMPLATE_TITLE__', 'My Movie App')

    # Hole alle Filme aus der SQL-Datenbank
    movie_dict = storage.list_movies()

    # Erstelle HTML für jeden Film
    movie_grid_html = ""
    for title, values in movie_dict.items():
        movie_grid_html += f"""    <li>
        <div class="movie">
            <img class="movie-poster" src="{values['img_url']}">
            <div class="movie-title">{title}</div>
            <div class="movie-year">{values['year']}</div>
        </div>
    </li>
"""

    # Ändere den Platzhalter __TEMPLATE_MOVIE_GRID__
    html_content = html_content.replace('__TEMPLATE_MOVIE_GRID__', movie_grid_html)

    # Speichere den neuen Inhalt in der Datei index.html
    with open('index.html', 'w', encoding='utf-8') as file:
        file.write(html_content)

    print("Website successfully generated! Open index.html in your browser.")

def main():
    """Main function to run the movie management program."""
        
    
    print("Welcome to the Movie Management System!")

    while True:
        try:
            print("\n" + "=" * 40)
            print("Menu:")
            print("1. List movies")
            print("2. Add movie")
            print("3. Delete movie")
            print("4. Update movie")
            print("5. Stats")
            print("6. Random movie")
            print("7. Search movie")
            print("8. Movies sorted by rating")
            print("9. Generate Website")
            print("Press Enter to exit")
            print("=" * 40)

            command_int = get_valid_menu_choice()

            if command_int is None:
                print("Goodbye!")
                break

            if command_int == 1:
                list_movies()
            elif command_int == 2:
                add_movie()
            elif command_int == 3:
                del_movie()
            elif command_int == 4:
                update_rating()
            elif command_int == 5:
                pass #stats()
            elif command_int == 6:
                pass #random_movie()
            elif command_int == 7:
                pass #find_movie()
            elif command_int == 8:
                pass #sort_by_rating()
            elif command_int == 9:
                generate_website()
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()