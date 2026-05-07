import json
from pathlib import Path

SAVE_PATH = Path("data/save_game.json")


def default_game_state():
    return {
        "player": {
            "name": "Adventurer",
            "health": 100,
            "inventory": {}
        },
        "world": {
            "location": "Abandoned Castle Gate",
            "visited_locations": ["Abandoned Castle Gate"]
        },
        "quests": [],
        "history": []
    }


def load_game():
    if SAVE_PATH.exists():
        try:
            with open(SAVE_PATH, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return default_game_state()

    return default_game_state()


def save_game(state):
    SAVE_PATH.parent.mkdir(exist_ok=True)

    with open(SAVE_PATH, "w") as file:
        json.dump(state, file, indent=4)