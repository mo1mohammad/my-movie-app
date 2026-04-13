import random
import requests
import movie_storage_sql as storage

# Profi-Tipp: API-Key sollte eigentlich in einer .env Datei stehen
# Für das Portfolio kannst du ihn hier leer lassen und in der README erklären
API_KEY = "DEIN_API_KEY" 

def fetch_movie_from_api(title):
    """Holt Daten von OMDb."""
    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={title}"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        if data.get("Response") == "True":
            return {
                "title": data.get("Title"),
                "year": int(data.get("Year")[:4]) if data.get("Year") else 0,
                "rating": float(data.get("imdbRating")) if data.get("imdbRating") != "N/A" else 0.0,
                "poster": data.get("Poster")
            }
    except Exception:
        return None
    return None

def command_statistics():
    """Berechnet Statistiken über die Filme."""
    movies = storage.list_movies()
    if not movies:
        print("No movies for stats.")
        return
    ratings = [data['rating'] for data in movies.values()]
    avg = sum(ratings) / len(ratings)
    best = max(movies, key=lambda k: movies[k]['rating'])
    print(f"Average Rating: {avg:.2f}")
    print(f"Best Movie: {best} ({movies[best]['rating']})")

def command_generate_website():
    """Erstellt die index.html Datei."""
    movies = storage.list_movies()
    try:
        with open("index_template.html", "r", encoding="utf-8") as file:
            template = file.read()
    except FileNotFoundError:
        print("Template missing!")
        return
    
    grid = ""
    for title, data in movies.items():
        poster = data.get('poster') or "https://via.placeholder.com/150"
        grid += f'<li><div class="movie"><img class="movie-poster" src="{poster}"/><div class="movie-title">{title}</div><div class="movie-year">{data["year"]}</div></div></li>'
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(template.replace("__TEMPLATE_TITLE__", "My Movie App").replace("__TEMPLATE_MOVIE_GRID__", grid))
    print("Website generated!")

def main():
    while True:
        print("\n********** My Movies Database **********")
        print("0. Exit\n1. List movies\n2. Add movie\n3. Delete movie\n5. Stats\n9. Generate website")
        choice = input("\nChoice: ")
        if choice == "0": break
        elif choice == "1":
            for t, d in storage.list_movies().items(): print(f"- {t} ({d['year']})")
        elif choice == "2":
            title = input("Title: ")
            m = fetch_movie_from_api(title)
            if m: storage.add_movie(m['title'], m['year'], m['rating'], m['poster'])
        elif choice == "5": command_statistics()
        elif choice == "9": command_generate_website()

if __name__ == "__main__":
    main()
