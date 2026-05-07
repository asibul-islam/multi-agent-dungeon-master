WORLD = {

    "Abandoned Castle Gate": {
        "description": "A massive rusted gate stands before you. The castle beyond feels silent and dangerous.",
        "exits": ["Castle Entrance Hall"],
        "items": [],
        "is_dark": False
    },

    "Castle Entrance Hall": {
        "description": "Dust covers the cracked stone floor. Torn banners hang from the walls.",
        "exits": [
            "Abandoned Castle Gate",
            "Dark Corridor"
        ],
        "items": ["torch"],
        "is_dark": False
    },

    "Dark Corridor": {
        "description": "The corridor is narrow and freezing cold. Strange whispers echo through the darkness.",
        "exits": ["Castle Entrance Hall"],
        "items": [],
        "is_dark": True
    }

}