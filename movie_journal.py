"""Logic functions for the movie journal program."""

from typing import Any


def validate_rating(rating: float) -> bool:
    """Check whether a rating is between 1 and 10.

    Returns:
        bool: True if valid, otherwise False.
    """
    try:
        rating = float(rating)
    except (ValueError, TypeError):
        return False

    return rating >= 1 and rating <= 10


def normalize_title(title: str) -> str:
    """Clean a movie title for searching.

    Returns:
        str: Lowercase title without surrounding whitespace.
    """
    return title.strip().lower()


def find_movie(movies: list[dict[str, Any]], title: str) -> dict[str, Any] | None:
    """Find a movie by its title.

    Returns:
        dict | None: Matching movie, or None if not found.
    """
    cleaned_title = normalize_title(title)

    for movie in movies:
        if normalize_title(movie["title"]) == cleaned_title:
            return movie

    return None


def count_movies(movies: list[dict[str, Any]]) -> int:
    """Count the number of movies in the journal.

    Returns:
        int: Total number of movies.
    """
    return len(movies)


def calculate_average_rating(movies: list[dict[str, Any]]) -> float:
    """Calculate the average rating of all movies.

    Returns:
        float: Average rating, or 0.0 if there are no movies.
    """
    if not movies:
        return 0.0

    total = 0.0

    for movie in movies:
        total += float(movie["rating"])

    return total / len(movies)


def get_highest_rated_movie(movies: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Find the highest-rated movie.

    Returns:
        dict | None: Highest-rated movie, or None if empty.
    """
    if not movies:
        return None

    highest_movie = movies[0]

    for movie in movies:
        if float(movie["rating"]) > float(highest_movie["rating"]):
            highest_movie = movie

    return highest_movie


def get_lowest_rated_movie(movies: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Find the lowest-rated movie.

    Returns:
        dict | None: Lowest-rated movie, or None if empty.
    """
    if not movies:
        return None

    lowest_movie = movies[0]

    for movie in movies:
        if float(movie["rating"]) < float(lowest_movie["rating"]):
            lowest_movie = movie

    return lowest_movie


def filter_movies_by_rating(
    movies: list[dict[str, Any]], minimum_rating: float
) -> list[dict[str, Any]]:
    """Return movies with ratings at or above the minimum.

    Returns:
        list: Movies meeting the minimum rating.
    """
    matching_movies = []

    for movie in movies:
        if float(movie["rating"]) >= minimum_rating:
            matching_movies.append(movie)

    return matching_movies
