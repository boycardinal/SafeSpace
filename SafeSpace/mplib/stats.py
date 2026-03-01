import requests
import matplotlib.pyplot as plt
from collections import Counter
from datetime import datetime
import os

def _fetch_entries(api_url):
    """Helper to GET journal entries from the API and return a list."""
    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: {response.text}")
    except Exception as ex:
        print(f"Failed to connect to the server: {ex}")
    return []


def plot_statistics(api_url="http://localhost:8081/journals/", output_path="statPics/logs_stats.png"):
    """Generate a combined statistics image showing logs per month and per week.

    The function writes a chart image to the given ``output_path``. By
    default this is ``statPics/logs_stats.png`` but callers can supply a
    different name (e.g. to add a timestamp) if they need to avoid client-side
    caching.
    """
    img_path = output_path

    entries = _fetch_entries(api_url)
    if not entries:
        return

    months = []
    weeks = []
    for entry in entries:
        date_str = entry.get("date", "")
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
            months.append(dt.strftime("%Y-%m"))
            # ISO week number, e.g. '2026-W09'
            weeks.append(f"{dt.isocalendar()[0]}-W{dt.isocalendar()[1]:02d}")
        except Exception:
            continue

    month_counts = Counter(months)
    sorted_months = sorted(month_counts.keys())
    month_values = [month_counts[m] for m in sorted_months]

    week_counts = Counter(weeks)
    sorted_weeks = sorted(week_counts.keys())
    week_values = [week_counts[w] for w in sorted_weeks]

    # Create a figure with two subplots
    fig, axes = plt.subplots(nrows=2, ncols=1, figsize=(10, 8))

    axes[0].bar(sorted_months, month_values, color="skyblue")
    axes[0].set_title("Journal Logs per Month")
    axes[0].set_ylabel("# Logs")
    axes[0].tick_params(axis="x", rotation=45)

    axes[1].bar(sorted_weeks, week_values, color="lightgreen")
    axes[1].set_title("Journal Logs per Week")
    axes[1].set_ylabel("# Logs")
    axes[1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    os.makedirs(os.path.dirname(img_path), exist_ok=True)
    fig.savefig(img_path)
    plt.close(fig)
