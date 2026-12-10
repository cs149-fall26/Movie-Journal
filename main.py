
"""Main module for the movie journal program."""

import os

from movie_journal import (
    calculate_average_rating,
    count_movies,
    find_movie,
    get_highest_rated_movie,
    get_lowest_rated_movie,
    validate_rating,
)
from movie_chart import display_movie_chart
from storage import append_movie, read_movies


MOVIES_FILE = os.path.join(os.path.dirname(__file__), "movies.csv")


def display_movies(movies: list) -> None:
    """Print all movies in the journal."""
    if not movies:
        print("Your movie journal is empty.")
        return

    print("\nYour Movie Journal")
    print("-" * 70)

    for movie in movies:
        print(f"Title: {movie.get('title', 'Unknown')}")
        print(
            f"Watched: {movie.get('date', 'Unknown')} "
            f"at {movie.get('time', 'Unknown')}"
        )
        print(f"Rating: {float(movie['rating']):.1f}/10")
        print(f"Notes: {movie.get('notes') or 'No notes available'}")
        print("-" * 70)


def add_movie() -> None:
    """Ask the user for movie information and save it."""
    title = input("Movie title: ").strip()

    while not title:
        print("The title cannot be empty.")
        title = input("Movie title: ").strip()

    date = input("Date watched (MM/DD/YYYY): ").strip()
    time = input("Time watched (for example, 7:30 PM): ").strip()

    while True:
        rating_text = input("Your rating (1-10): ").strip()

        try:
            rating = float(rating_text)

            if validate_rating(rating):
                break

            print("Rating must be between 1 and 10.")

        except ValueError:
            print("Please enter a valid number.")

    notes = input("Notes about the movie: ").strip()

    movie = {
        "title": title,
        "date": date,
        "time": time,
        "rating": rating,
        "notes": notes,
    }

    append_movie(MOVIES_FILE, movie)

    print(f"\n{title} was added to your journal!")
    print(f"Saved to: {MOVIES_FILE}")


def search_movies(movies: list) -> None:
    """Search the journal for a movie title."""
    title = input("Enter the movie title to search for: ")
    movie = find_movie(movies, title)

    if movie is None:
        print("That movie was not found.")
    else:
        display_movies([movie])


def display_statistics(movies: list) -> None:
    """Display the journal's movie statistics."""
    if not movies:
        print("Add a movie before viewing statistics.")
        return

    highest_movie = get_highest_rated_movie(movies)
    lowest_movie = get_lowest_rated_movie(movies)

    print("\nMovie Journal Statistics")
    print(f"Movies watched: {count_movies(movies)}")
    print(f"Average rating: {calculate_average_rating(movies):.2f}/10")

    print(
        f"Highest rated: {highest_movie['title']} "
        f"({float(highest_movie['rating']):.1f}/10)"
    )

    print(
        f"Lowest rated: {lowest_movie['title']} "
        f"({float(lowest_movie['rating']):.1f}/10)"
    )


def main() -> None:
    """Run the movie journal menu."""
    movies = read_movies(MOVIES_FILE)
    choice = ""

    while choice != "6":
        print("\n===== Movie Journal =====")
        print("1. Add a movie")
        print("2. Display all movies")
        print("3. Search for a movie")
        print("4. View statistics")
        print("5. View movie watching chart")
        print("6. Save and quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_movie()
            movies = read_movies(MOVIES_FILE)

        elif choice == "2":
            display_movies(movies)

        elif choice == "3":
            search_movies(movies)

        elif choice == "4":
            display_statistics(movies)

        elif choice == "5":
            display_movie_chart(movies)

        elif choice == "6":
            print("Your movie journal has been saved. Goodbye!")

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
