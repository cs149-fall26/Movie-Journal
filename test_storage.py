
"""Tests for movie journal CSV storage functions."""

import csv

from storage import append_movie, read_movies


def test_read_movies(tmp_path):
    """Test reading movie records."""
    filename = tmp_path / "movies.csv"

    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "date", "time", "rating", "notes"],
        )
        writer.writeheader()
        writer.writerow({
            "title": "The Matrix",
            "date": "12/01/2026",
            "time": "7:30 PM",
            "rating": "9.0",
            "notes": "Great movie",
        })

    movies = read_movies(str(filename))

    assert len(movies) == 1
    assert movies[0]["title"] == "The Matrix"
    assert movies[0]["rating"] == 9.0


def test_read_movies_missing_file(tmp_path):
    """Test reading a missing file."""
    filename = tmp_path / "missing.csv"

    assert read_movies(str(filename)) == []


def test_read_movies_empty_file(tmp_path):
    """Test reading an empty file."""
    filename = tmp_path / "empty.csv"
    filename.write_text("", encoding="utf-8")

    assert read_movies(str(filename)) == []


def test_append_movie(tmp_path):
    """Test appending a movie."""
    filename = tmp_path / "movies.csv"

    movie = {
        "title": "Finding Nemo",
        "date": "12/02/2026",
        "time": "5:00 PM",
        "rating": 8.5,
        "notes": "Fun movie",
    }

    append_movie(str(filename), movie)

    movies = read_movies(str(filename))

    assert len(movies) == 1
    assert movies[0]["title"] == "Finding Nemo"
    assert movies[0]["rating"] == 8.5


def test_append_multiple_movies(tmp_path):
    """Test appending multiple movies."""
    filename = tmp_path / "movies.csv"

    movie1 = {
        "title": "The Matrix",
        "date": "12/01/2026",
        "time": "7:00 PM",
        "rating": 9.0,
        "notes": "Great",
    }

    movie2 = {
        "title": "Shrek",
        "date": "12/02/2026",
        "time": "8:00 PM",
        "rating": 8.0,
        "notes": "Funny",
    }

    append_movie(str(filename), movie1)
    append_movie(str(filename), movie2)

    movies = read_movies(str(filename))

    assert len(movies) == 2
    assert movies[0]["title"] == "The Matrix"
    assert movies[1]["title"] == "Shrek"


def test_append_movie_to_empty_file(tmp_path):
    """Test appending a movie to an existing empty file."""
    filename = tmp_path / "movies.csv"
    filename.write_text("", encoding="utf-8")

    movie = {
        "title": "Shrek",
        "date": "12/02/2026",
        "time": "8:00 PM",
        "rating": 8.0,
        "notes": "Funny movie",
    }

    append_movie(str(filename), movie)

    movies = read_movies(str(filename))

    assert len(movies) == 1
    assert movies[0]["title"] == "Shrek"


def test_append_movie_creates_new_file(tmp_path):
    """Test appending a movie when the file does not exist."""
    filename = tmp_path / "new_movies.csv"

    movie = {
        "title": "Avatar",
        "date": "12/03/2026",
        "time": "7:00 PM",
        "rating": 9.0,
        "notes": "Amazing movie",
    }

    append_movie(str(filename), movie)

    movies = read_movies(str(filename))

    assert len(movies) == 1
    assert movies[0]["title"] == "Avatar"


def test_append_movie_to_existing_file(tmp_path):
    """Test appending a movie without writing another header."""
    filename = tmp_path / "movies.csv"

    movie1 = {
        "title": "Shrek",
        "date": "12/02/2026",
        "time": "8:00 PM",
        "rating": 8.0,
        "notes": "Funny movie",
    }

    movie2 = {
        "title": "Avatar",
        "date": "12/03/2026",
        "time": "7:00 PM",
        "rating": 9.0,
        "notes": "Amazing movie",
    }

    append_movie(str(filename), movie1)
    append_movie(str(filename), movie2)

    movies = read_movies(str(filename))

    assert len(movies) == 2
    assert movies[0]["title"] == "Shrek"
    assert movies[1]["title"] == "Avatar"


def test_read_movies_skips_invalid_rating(tmp_path):
    """Test skipping a movie with an invalid rating."""
    filename = tmp_path / "movies.csv"

    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "title", "date", "time", "rating", "notes"
        ])
        writer.writeheader()
        writer.writerow({
            "title": "Invalid Movie",
            "date": "12/01/2026",
            "time": "7:00 PM",
            "rating": "invalid",
            "notes": "Bad rating",
        })
        writer.writerow({
            "title": "The Matrix",
            "date": "12/02/2026",
            "time": "8:00 PM",
            "rating": "9.0",
            "notes": "Great movie",
        })

    movies = read_movies(str(filename))

    assert len(movies) == 1
    assert movies[0]["title"] == "The Matrix"
