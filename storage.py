
"""Functions for reading and writing movie records in a CSV file."""

import csv
import os
from typing import Any

FIELDNAMES = ["title", "date", "time", "rating", "notes"]


def read_movies(filename: str) -> list[dict[str, Any]]:
    """Read movie records from a CSV file.

    Returns:
        list: A list of movie dictionaries.
    """
    movies = []

    if not os.path.exists(filename):
        return movies

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                movie = {
                    "title": row.get("title") or "Unknown",
                    "date": row.get("date") or "",
                    "time": row.get("time") or "",
                    "rating": float(row["rating"]),
                    "notes": row.get("notes") or "",
                }

                movies.append(movie)

            except (ValueError, TypeError, KeyError):
                continue

    return movies


def append_movie(filename: str, movie: dict[str, Any]) -> None:
    """Append a movie to the existing CSV file."""
    file_exists = os.path.exists(filename)
    needs_header = not file_exists or os.path.getsize(filename) == 0

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

        if needs_header:
            writer.writeheader()

        writer.writerow({
            "title": movie.get("title", ""),
            "date": movie.get("date", ""),
            "time": movie.get("time", ""),
            "rating": movie.get("rating", ""),
            "notes": movie.get("notes", ""),
        })
