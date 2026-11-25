"""Functions for the players of the team (User Stories 4 and 5)."""


def create_player(first_name, last_name, position, jersey_number):
    """Return a new player as a dictionary."""
    player = {
        "first_name": first_name,
        "last_name": last_name,
        "position": position,
        "jersey_number": jersey_number,
        "goals": 0,
        "assists": 0,
        "appearances": 0,
    }
    return player