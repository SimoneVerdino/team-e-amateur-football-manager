"""Functions for goals, assists and appearances (User Story 6)."""

from players import find_player, ask_for_number


def statistics_text(player):
    """Return the statistics of a player as one line of text."""
    return (f"{player['name']}: {player['goals']} goals, "
            f"{player['assists']} assists, "
            f"{player['appearances']} appearances")


def add_statistics(player, goals, assists, appearances):
    """Add the new values to the old totals of the player."""
    player["goals"] = player["goals"] + goals
    player["assists"] = player["assists"] + assists
    player["appearances"] = player["appearances"] + appearances


# ---------- User Story 6: Manage player statistics ----------

def manage_statistics(team):
    """Search a player, show his statistics and add new values."""
    search_term = input("Search for a player: ")
    i = find_player(team, search_term)
    if i == -1:
        print("No player found.")
    else:
        player = team[i]
        print(statistics_text(player))
        goals = ask_for_number("Goals to add: ", 0, 99)
        assists = ask_for_number("Assists to add: ", 0, 99)
        appearances = ask_for_number("Appearances to add: ", 0, 99)
        add_statistics(player, goals, assists, appearances)
        print("New totals:")
        print(statistics_text(player))
