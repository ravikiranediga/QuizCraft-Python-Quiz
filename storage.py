
import json
from pathlib import Path


# Project data files
BASE_DIR = Path(__file__).resolve().parent
DECKS_FILE = BASE_DIR / "decks.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_decks(path=DECKS_FILE):
    """Load question decks from the JSON file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Deck data must be a JSON object.")

        return data

    except FileNotFoundError:
        print("Error: decks.json was not found.")
        return {}

    except json.JSONDecodeError:
        print("Error: decks.json contains invalid JSON.")
        return {}


def load_progress(path=PROGRESS_FILE):
    """Load saved player progress or return an empty dictionary."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("Warning: Invalid progress format. Starting fresh.")
            return {}

        return data

    except FileNotFoundError:
        # First run: create an empty progress file.
        save_progress({}, path)
        return {}

    except json.JSONDecodeError:
        print("Warning: progress.json is invalid. Starting fresh.")
        return {}


def save_progress(progress, path=PROGRESS_FILE):
    """Save all player progress to the JSON file."""

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def update_player_stats(progress, player_name, result):
    """Update a player's attempts, best score and quiz history."""

    player_name = player_name.strip()

    if not player_name:
        raise ValueError("Player name cannot be empty.")

    deck_name = result["deck"]
    score = result["score"]
    total = result["total"]

    percentage = (
        round(score / total * 100, 2) if total else 0
    )

    # Create player record if it does not exist.
    if player_name not in progress:
        progress[player_name] = {}

    # Create deck record if it does not exist.
    if deck_name not in progress[player_name]:
        progress[player_name][deck_name] = {
            "attempts": 0,
            "best_score": 0,
            "history": []
        }

    deck_stats = progress[player_name][deck_name]

    # Update statistics.
    deck_stats["attempts"] += 1
    deck_stats["best_score"] = max(
        deck_stats["best_score"],
        percentage
    )

    # Save this quiz attempt.
    history_record = {
        "score": score,
        "total": total,
        "percentage": percentage,
        "date": result["date"],
        "wrong_answers": result.get("wrong_answers", [])
    }

    deck_stats["history"].append(history_record)

    return progress
def save_decks(decks, path=DECKS_FILE):
    """Save all quiz decks to the JSON file."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(decks, file, indent=4, ensure_ascii=False)

        print("\nDeck saved successfully!")

    except (OSError, TypeError) as error:
        print("\nUnable to save deck:", error)
        return False

    return True
