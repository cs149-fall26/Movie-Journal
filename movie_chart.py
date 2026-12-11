
"""Display a chart of movies watched by date."""

from collections import defaultdict
from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from typing import Any


def display_movie_chart(movies: list[dict[str, Any]]) -> None:
    """Display a chart showing movies watched on each date."""

    if not movies:
        print("Add movies before viewing the chart.")
        return

    movies_by_date = defaultdict(list)

    for movie in movies:
        try:
            date = datetime.strptime(
                movie["date"], "%m/%d/%Y"
            )
            movies_by_date[date].append(movie["title"])

        except (ValueError, TypeError):
            continue

    if not movies_by_date:
        print("No valid movie dates were found.")
        return

    dates = sorted(movies_by_date)
    counts = [len(movies_by_date[date]) for date in dates]

    fig, ax = plt.subplots()

    scatter = ax.scatter(dates, counts, s=90)

    ax.set_title("Movies Watched Over Time")
    ax.set_xlabel("Date Watched")
    ax.set_ylabel("Number of Movies")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%d/%Y"))

    plt.xticks(rotation=45)
    ax.grid(True)

    annotation = ax.annotate(
        "",
        xy=(0, 0),
        xytext=(15, 15),
        textcoords="offset points",
        bbox=dict(boxstyle="round", fc="white"),
        arrowprops=dict(arrowstyle="->"),
    )

    annotation.set_visible(False)

    def on_hover(event):
        """Display movie titles when hovering over a point."""
        if event.inaxes != ax:
            return

        contains, details = scatter.contains(event)

        if contains:
            index = details["ind"][0]
            date = dates[index]

            titles = "\n".join(movies_by_date[date])

            annotation.xy = (dates[index], counts[index])
            annotation.set_text(
                f"{date.strftime('%m/%d/%Y')}\n{titles}"
            )
            annotation.set_visible(True)
            fig.canvas.draw_idle()

        else:
            if annotation.get_visible():
                annotation.set_visible(False)
                fig.canvas.draw_idle()

    fig.canvas.mpl_connect("motion_notify_event", on_hover)

    fig.autofmt_xdate()
    plt.tight_layout()
    plt.show()
