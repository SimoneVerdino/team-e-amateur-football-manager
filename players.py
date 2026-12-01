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

def create_sample_team():
    """Return a list with 15 players."""
    team = []
    team.append(create_player("Marco", "Keller", "Goalkeeper", 1))
    team.append(create_player("Jonas", "Frei", "Defender", 2))
    team.append(create_player("Nico", "Brunner", "Defender", 3))
    team.append(create_player("Elias", "Huber", "Defender", 4))
    team.append(create_player("David", "Weber", "Defender", 5))
    team.append(create_player("Lars", "Baumann", "Midfielder", 6))
    team.append(create_player("Timo", "Schmid", "Midfielder", 7))
    team.append(create_player("Fabio", "Rossi", "Striker", 9))
    team.append(create_player("Leon", "Graf", "Midfielder", 10))
    team.append(create_player("Noah", "Fischer", "Striker", 11))
    team.append(create_player("Samuel", "Meyer", "Goalkeeper", 12))
    team.append(create_player("Jan", "Wyss", "Defender", 13))
    team.append(create_player("Robin", "Steiner", "Midfielder", 14))
    team.append(create_player("Kevin", "Moser", "Midfielder", 15))
    team.append(create_player("Luis", "Gerber", "Striker", 16))
    return team

def player_text(player):
    """Return one line of text, for example: #8 Luca Meier - Midfielder."""
    number = player["jersey_number"]
    name = player["first_name"] + " " + player["last_name"]
    return f"#{number} {name} - {player['position']}"


def add_player(team, first_name, last_name, position, jersey_number):
    """Add a new player at the end of the team list."""
    new_player = create_player(first_name, last_name, position,
                               jersey_number)
    team.append(new_player)


def find_player(team, search_term):
    """Return the position of the player in the list, or -1."""
    term = search_term.strip().lower()
    # i is the position in the list: 0, 1, 2, ...
    for i in range(len(team)):
        first_name = team[i]["first_name"].lower()
        last_name = team[i]["last_name"].lower()
        if term == first_name or term == last_name:
            return i
    # -1 means that no player was found
    return -1


def remove_player(team, i):
    """Remove the player at position i from the team list."""
    del team[i]