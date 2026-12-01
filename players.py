"""Functions for the players of the team (User Stories 4 and 5)."""


# ---------- Basic functions used by all user stories ----------

def create_player(name, position, jersey_number):
    """Return a new player as a dictionary."""
    player = {
        "name": name,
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
    team.append(create_player("Marco Keller", "Goalkeeper", 1))
    team.append(create_player("Jonas Frei", "Defender", 2))
    team.append(create_player("Nico Brunner", "Defender", 3))
    team.append(create_player("Elias Huber", "Defender", 4))
    team.append(create_player("David Weber", "Defender", 5))
    team.append(create_player("Lars Baumann", "Midfielder", 6))
    team.append(create_player("Timo Schmid", "Midfielder", 7))
    team.append(create_player("Fabio Rossi", "Striker", 9))
    team.append(create_player("Leon Graf", "Midfielder", 10))
    team.append(create_player("Noah Fischer", "Striker", 11))
    team.append(create_player("Samuel Meyer", "Goalkeeper", 12))
    team.append(create_player("Jan Wyss", "Defender", 13))
    team.append(create_player("Robin Steiner", "Midfielder", 14))
    team.append(create_player("Kevin Moser", "Midfielder", 15))
    team.append(create_player("Luis Gerber", "Striker", 16))
    return team


def player_text(player):
    """Return one line of text, for example: #8 Luca Meier - Midfielder."""
    return (f"#{player['jersey_number']} {player['name']} - "
            f"{player['position']}")


def is_number_in_range(text, lowest, highest):
    """Return True if text is a whole number from lowest to highest."""
    # Go through every allowed number, for example 1, 2, 3 ... 99
    for number in range(lowest, highest + 1):
        # str(8) gives the text "8", so we can compare it with the input
        if text == str(number):
            return True
    return False


def ask_for_number(question, lowest, highest):
    """Ask again and again until the answer is a valid number."""
    text = input(question).strip()
    while not is_number_in_range(text, lowest, highest):
        print(f"Please enter a number from {lowest} to {highest}.")
        text = input(question).strip()
    # The text is valid now, so int() works
    return int(text)


def ask_for_text(question):
    """Ask again and again until the answer is not empty."""
    text = input(question).strip()
    while text == "":
        print("This field must not be empty.")
        text = input(question).strip()
    return text


def find_player(team, search_term):
    """Return the position of the first matching player, or -1.

    "Luca" finds "Luca Meier", because "luca" is inside "luca meier".
    """
    term = search_term.strip().lower()
    if term == "":
        return -1
    # i is the position in the list: 0, 1, 2, ...
    for i in range(len(team)):
        name = team[i]["name"].lower()
        if term in name:
            return i
    # -1 means that no player was found
    return -1


# ---------- User Story 4: View all players ----------

def show_all_players(team):
    """Print all players of the team."""
    if len(team) == 0:
        print("No players registered yet")
    else:
        print(f"Players in the team: {len(team)}")
        for player in team:
            print(player_text(player))


# ---------- User Story 5: Add and remove players ----------

def add_new_player(team):
    """Ask for the data of a new player and add him to the team."""
    name = ask_for_text("Name: ")
    position = ask_for_text("Position: ")
    jersey_number = ask_for_number("Jersey number (1-99): ", 1, 99)
    new_player = create_player(name, position, jersey_number)
    team.append(new_player)
    print(f"{name} was added.")
    print(f"The team has {len(team)} players.")


def remove_existing_player(team):
    """Search a player and remove him after the user confirms."""
    search_term = input("Search for a player: ")
    i = find_player(team, search_term)
    if i == -1:
        print("No player found.")
    else:
        print(f"Player to be removed: {player_text(team[i])}")
        answer = input("Do you really want to remove him? (y/n): ")
        if answer.strip().lower() == "y":
            # del removes the player at position i from the list
            del team[i]
            print(f"The player was removed. "
                  f"The team has {len(team)} players.")
        else:
            print("Nothing was removed.")


# The list of players that the whole program uses
players = create_sample_team()