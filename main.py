from game_state import load_game, save_game
from game_master import process_action

def show_state(state):
    print("\n--- Current Game State ---")
    print(f"Player: {state['player']['name']}")
    print(f"Health: {state['player']['health']}")
    print(f"Location: {state['world']['location']}")
    print(f"Inventory: {state['player']['inventory']}")
    print("--------------------------")


def main():
    state = load_game()

    print("Welcome to AI Dungeon Master!")
    print("Type 'quit' to exit.\n")

    while True:
        show_state(state)

        action = input("\nWhat do you want to do? ")

        if action.lower() == "quit":
            save_game(state)
            print("Game saved. Goodbye!")
            break

        state, response = process_action(state, action)
        save_game(state)

        print(f"\nDungeon Master: {response}")


if __name__ == "__main__":
    main()