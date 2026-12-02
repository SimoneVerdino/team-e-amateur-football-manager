"""Functions for goals, assists and appearances (User Story 6)."""

from players import find_player, ask_for_number


def statistics_text(player):
    """Return the statistics of a player as one line of text."""
    return (f"{player['name']}: {player['goals']} goals, "
            f"{player['assists']} assists, "
            f"{player['appearances']} appearances")