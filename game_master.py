from world import WORLD

def extract_move_destination(action):

    movement_phrases = [
        "go to ",
        "move to ",
        "walk to ",
        "enter ",
        "go "
    ]

    for phrase in movement_phrases:

        if action.startswith(phrase):
            destination = action.replace(phrase, "").strip().title()
            return destination

    return None

def process_action(state, action):
    action = action.lower().strip()
    location = state["world"]["location"]

    if "open gate" in action or "enter" in action or "castle" in action:
        if location == "Abandoned Castle Gate":
            state["world"]["location"] = "Castle Entrance Hall"

            if "Castle Entrance Hall" not in state["world"]["visited_locations"]:
                state["world"]["visited_locations"].append("Castle Entrance Hall")

            response = "The old iron gate creaks open. You step into the Castle Entrance Hall."
        else:
            response = "There is no gate to open here."

    elif "look" in action or "inspect" in action:
        current_location = state["world"]["location"]
        location_data = WORLD[current_location]
        is_dark = location_data.get("is_dark", False)
        inventory = state["player"]["inventory"]

        torch_lit = (
                "torch" in inventory
                and inventory["torch"]["lit"]
        )

        description = location_data["description"]

        if is_dark and not torch_lit:
            response = "It is too dark to see clearly."
            return state, response

        items = location_data["items"]
        exits = location_data["exits"]

        if items:
            item_text = f"You see: {', '.join(items)}."
        else:
            item_text = "There are no visible items here."

        if exits:
            exit_text = f"Exits: {', '.join(exits)}."
        else:
            exit_text = "There are no obvious exits."

        response = f"{description}\n{item_text}\n{exit_text}"

    elif action.startswith("take "):
        current_location = state["world"]["location"]
        location_data = WORLD[current_location]
        item_name = action.replace("take ", "").strip()

        if item_name in location_data["items"]:
            location_data["items"].remove(item_name)
            state["player"]["inventory"][item_name] = {
                "lit": False
            }
            response = f"You picked up the {item_name}."

        else:
            response = f"There is no {item_name} here."

    elif action == "turn on torch" or action == "light torch":
        inventory = state["player"]["inventory"]

        if "torch" in inventory:
            inventory["torch"]["lit"] = True
            response = "You light the torch. Warm orange light fills the dark hall."
        else:
            response = "You do not have a torch to light."

    elif extract_move_destination(action):
        destination = extract_move_destination(action)
        current_location = state["world"]["location"]
        available_exits = WORLD[current_location]["exits"]

        if destination in available_exits:
            state["world"]["location"] = destination

            if destination not in state["world"]["visited_locations"]:
                state["world"]["visited_locations"].append(destination)

            response = f"You move to the {destination}."

        else:
            response = f"You cannot go to {destination} from here."

    else:
        response = "The dungeon master does not understand that action yet."

    state["history"].append({
        "action": action,
        "response": response
    })

    return state, response