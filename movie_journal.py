
"""Logic functions for the movie journal program."""


def validate_rating(rating):
    """Check whether a rating is between 1 and 10."""
    try:
        rating = float(rating)
    except (ValueError, TypeError):
        return False

    return 1 <= rating <= 10


def normalize_title(title: str) -> str:
    """Clean a movie title for searching."""
    return title.strip().lower()


def find_movie(movies: list, title: str) -> dict | None:
    """Find a movie by its title."""
    cleaned_title = normalize_title(title)

    for movie in movies:
        if normalize_title(movie["title"]) == cleaned_title:
            return movie

    return None


def count_movies(movies: list) -> int:
    """Count the number of movies in the journal."""
    return len(movies)


def calculate_average_rating(movies: list) -> float:
    """Calculate the average rating of all movies."""
    if not movies:
        return 0.0

    total = 0.0

    for movie in movies:
        total += float(movie["rating"])

    return total / len(movies)


def get_highest_rated_movie(movies: list) -> dict | None:
    """Find the highest-rated movie."""
    if not movies:
        return None

    highest_movie = movies[0]

    for movie in movies:
        if float(movie["rating"]) > float(highest_movie["rating"]):
            highest_movie = movie

    return highest_movie


def get_lowest_rated_movie(movies: list) -> dict | None:
    """Find the lowest-rated movie."""
    if not movies:
        return None

    lowest_movie = movies[0]

    for movie in movies:
        if float(movie["rating"]) < float(lowest_movie["rating"]):
            lowest_movie = movie

    return lowest_movie


def filter_movies_by_rating(movies: list, minimum_rating: float) -> list:
    """Return movies with ratings at or above the minimum."""
    matching_movies = []

    for movie in movies:
        if float(movie["rating"]) >= minimum_rating:
            matching_movies.append(movie)

    return matching_movies
