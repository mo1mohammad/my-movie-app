from sqlalchemy import create_engine, text

DB_URL = "sqlite:///movies.db"
engine = create_engine(DB_URL, echo=False)

# Tabelle mit POSTER-Spalte erstellen
with engine.connect() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE NOT NULL,
            year INTEGER NOT NULL,
            rating REAL NOT NULL,
            poster TEXT
        )
    """))
    connection.commit()

def list_movies():
    """Holt alle Filme inklusive Poster-URL."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating, poster FROM movies"))
        movies = result.fetchall()
    return {row[0]: {"year": row[1], "rating": row[2], "poster": row[3]} for row in movies}

def add_movie(title, year, rating, poster):
    """Speichert Filmdaten inklusive Poster-URL."""
    with engine.connect() as connection:
        try:
            connection.execute(text("""
                INSERT INTO movies (title, year, rating, poster) 
                VALUES (:title, :year, :rating, :poster)
            """), {"title": title, "year": year, "rating": rating, "poster": poster})
            connection.commit()
            print(f"Film '{title}' wurde erfolgreich hinzugefügt.")
        except Exception as e:
            print(f"Fehler beim Hinzufügen: {e}")

def delete_movie(title):
    """Löscht einen Film."""
    with engine.connect() as connection:
        result = connection.execute(text("DELETE FROM movies WHERE title = :title"), {"title": title})
        connection.commit()
        if result.rowcount > 0:
            print(f"Film '{title}' gelöscht.")
        else:
            print(f"Film '{title}' nicht gefunden.")
