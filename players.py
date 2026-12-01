players = [
    {
        "name": "Luca Meier",
        "age": 24,
        "position": "Midfielder",
        "jersey_number": 8,
        "status": "available",
        "goals": 3,
        "assists": 1,
        "appearances": 5
    },
    {
        "name": "Marco Rossi",
        "age": 22,
        "position": "Defender",
        "jersey_number": 4,
        "status": "injured",
        "goals": 0,
        "assists": 1,
        "appearances": 10
    }
]


def create_player(first_name, last_name, position, jersey_number):
    """Return a new player as a dictionary."""
    player = {
        "name": first_name + " " + last_name,
        "position": position,
        "jersey_number": jersey_number,
        "goals": 0,
        "assists": 0,
        "appearances": 0
    }
    return player