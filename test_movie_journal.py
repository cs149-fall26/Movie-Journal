
"""Tests for the movie journal logic functions."""

from movie_journal import (
    calculate_average_rating,
    count_movies,
    filter_movies_by_rating,
    find_movie,
    get_highest_rated_movie,
    get_lowest_rated_movie,
    normalize_title,
    validate_rating,
)


MOVIES = [
    {"title": "The Matrix", "rating": 9.0},
    {"title": "Finding Nemo", "rating": 8.0},
    {"title": "Cats", "rating": 3.5},
]


def test_validate_rating():
    """Test valid and invalid movie ratings."""
    assert validate_rating(1) is True
    assert validate_rating(7.5) is True
    assert validate_rating(10) is True
    assert validate_rating(0) is False
    assert validate_rating(10.1) is False
    assert validate_rating("hello") is False
    assert validate_rating(None) is False


def test_normalize_title():
    """Test cleaning movie titles."""
    assert normalize_title("  The Matrix  ") == "the matrix"
    assert normalize_title("FINDING NEMO") == "finding nemo"


def test_find_movie():
    """Test finding a movie by title."""
    assert find_movie(MOVIES, " the MATRIX ") == MOVIES[0]
    assert find_movie(MOVIES, "Avatar") is None
    assert find_movie([], "Avatar") is None


def test_count_movies():
    """Test counting movies."""
    assert count_movies(MOVIES) == 3
    assert count_movies([]) == 0


def test_calculate_average_rating():
    """Test calculating average ratings."""
    assert calculate_average_rating(MOVIES) == 20.5 / 3
    assert calculate_average_rating([]) == 0.0


def test_get_highest_rated_movie():
    """Test finding the highest-rated movie."""
    assert get_highest_rated_movie(MOVIES) == MOVIES[0]
    assert get_highest_rated_movie([]) is None

    reordered_movies = [MOVIES[1], MOVIES[2], MOVIES[0]]
    assert get_highest_rated_movie(reordered_movies) == MOVIES[0]


def test_get_lowest_rated_movie():
    """Test finding the lowest-rated movie."""
    assert get_lowest_rated_movie(MOVIES) == MOVIES[2]
    assert get_lowest_rated_movie([]) is None


def test_filter_movies_by_rating():
    """Test filtering movies by rating."""
    result = filter_movies_by_rating(MOVIES, 8.0)

    assert result == MOVIES[:2]

    result = filter_movies_by_rating(MOVIES, 10.0)
    assert result == []

    result = filter_movies_by_rating([], 5.0)
    assert result == []

    result = filter_movies_by_rating(MOVIES, 3.0)
    assert result == MOVIES
