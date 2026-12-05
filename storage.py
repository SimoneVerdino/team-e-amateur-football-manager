"""Functions to save the players in a file and load them again."""

FILENAME = "players.txt"


def save_players(team):
    """Write every player to the file, one value per line."""
    with open(FILENAME, "w") as outfile:
        for player in team:
            outfile.write(f"{player['name']}\n")
            outfile.write(f"{player['position']}\n")
            outfile.write(f"{player['jersey_number']}\n")
            outfile.write(f"{player['age']}\n")
            outfile.write(f"{player['status']}\n")
            outfile.write(f"{player['goals']}\n")
            outfile.write(f"{player['assists']}\n")
            outfile.write(f"{player['appearances']}\n")


def load_players():
    """Read all players from the file and return them as a list."""
    team = []

    try:
        with open(FILENAME, "r") as infile:
            lines = infile.readlines()

        if len(lines) == 0:
            return team
        elif len(lines) % 8 == 0:
            fields_per_player = 8
        elif len(lines) % 6 == 0:
            fields_per_player = 6
        else:
            print("The player file has an invalid format.")
            return team

        for i in range(0, len(lines), fields_per_player):
            if fields_per_player == 6:
                player = {
                    "name": lines[i].strip(),
                    "position": lines[i + 1].strip(),
                    "jersey_number": int(lines[i + 2].strip()),
                    "age": None,
                    "status": "available",
                    "goals": int(lines[i + 3].strip()),
                    "assists": int(lines[i + 4].strip()),
                    "appearances": int(lines[i + 5].strip()),
                }
            else:
                age_text = lines[i + 3].strip()

                player = {
                    "name": lines[i].strip(),
                    "position": lines[i + 1].strip(),
                    "jersey_number": int(lines[i + 2].strip()),
                    "age": int(age_text)
                        if age_text and age_text != "None" else None,
                    "status": lines[i + 4].strip(),
                    "goals": int(lines[i + 5].strip()),
                    "assists": int(lines[i + 6].strip()),
                    "appearances": int(lines[i + 7].strip()),
                }

            team.append(player)

    except FileNotFoundError:
        print(f"The file {FILENAME} was not found. Starting with no players.")

    return team
