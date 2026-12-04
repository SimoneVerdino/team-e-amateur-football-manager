"""Functions to save the players in a file and load them again."""

FILENAME = "players.txt"


def save_players(team):
    """Write every player to the file, one value per line."""
    with open(FILENAME, "w") as outfile:
        for player in team:
            outfile.write(f"{player['name']}\n")
            outfile.write(f"{player['position']}\n")
            outfile.write(f"{player['jersey_number']}\n")
            outfile.write(f"{player['goals']}\n")
            outfile.write(f"{player['assists']}\n")
            outfile.write(f"{player['appearances']}\n")


def load_players():
    """Read all players from the file and return them as a list.

    If the file does not exist yet, an empty list is returned.
    """
    team = []
    try:
        with open(FILENAME, "r") as infile:
            # Each player uses 6 lines; the first line is the name
            name = infile.readline()
            while name != "":
                position = infile.readline()
                jersey_number = infile.readline()
                goals = infile.readline()
                assists = infile.readline()
                appearances = infile.readline()
                 # rstrip("\n") removes the line break at the end
                player = {
                    "name": name.rstrip("\n"),
                    "position": position.rstrip("\n"),
                    "jersey_number": int(jersey_number.rstrip("\n")),
                    "goals": int(goals.rstrip("\n")),
                    "assists": int(assists.rstrip("\n")),
                    "appearances": int(appearances.rstrip("\n")),
                }
                team.append(player)
                name = infile.readline()
    except FileNotFoundError:
        print(f"The file {FILENAME} was not found. Starting with no players.")
    return team
