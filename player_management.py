"""Functions for updating player information and status."""

from players import find_player, ask_for_number, ask_for_text

# ---------- User Story 2: Update Player Information ----------


def display_player_details(player):
    """Display all information about a selected player."""

    print("\nPlayer information:")
    print(f"Name: {player['name']}")
    print(f"Age: {player['age']}")
    print(f"Position: {player['position']}")
    print(f"Jersey number: {player['jersey_number']}")
    print(f"Status: {player['status']}")


def select_player_to_edit(team):
    """Search for a player and select him for editing."""

    # Editing is not possible when the team roster is empty.
    if len(team) == 0:
        print("No players available to edit")
        return None

    search_term = input("Enter the name of the player to edit: ")

    i = find_player(team, search_term)

    # Check if a player was found
    if i == -1:
        print("No player found.")
        return None

    # Use the returned index to retrieve the matching player.
    player = team[i]

    display_player_details(player)

    # Return the selected player
    return player


def update_player_information(player):
    """Ask for new information and update the selected player."""

    # Ask for the new player information
    new_name = ask_for_text("New name: ")
    new_age = ask_for_number("New age (1-100): ", 1, 100)
    new_position = ask_for_text("New position: ")
    new_jersey_number = ask_for_number("New jersey number (1-99): ", 1, 99)

    player["name"] = new_name
    player["age"] = new_age
    player["position"] = new_position
    player["jersey_number"] = new_jersey_number

    print("\nPlayer information updated successfully.")

    display_player_details(player)


# ---------- Main function for User Story 2 ----------


def edit_player_information(team):
    """Search for a player and update his information."""

    player = select_player_to_edit(team)

    # Avoid updating the team when no matching player was found.
    if player is not None:
        update_player_information(player)


# ---------- User Story 3: Manage Player Status ----------


def update_player_status(player):
    """Ask for a new status and update the selected player."""

    # These are the only statuses accepted by the application.
    valid_statuses = ["available", "injured", "suspended"]

    # Asking the manager to enter the new status
    print("\nAvailable statuses:")
    print("available")
    print("injured")
    print("suspended")

    new_status = input("Enter the new player status: ").strip().lower()

    # Reject unknown statuses to preserve valid player data.
    if new_status in valid_statuses:

        player["status"] = new_status
        print("Player status updated successfully.")

    else:
        # Preserve the previous status when the new value is invalid.
        print("Invalid status. The previous status remains unchanged.")

    display_player_details(player)


def select_player_to_update(team):
    """Search for a player whose status should be updated."""

    # A status update requires an existing player in the roster.
    if len(team) == 0:
        print("No players available to update")
        return None

    # Asking the manager to enter the player's name
    search_term = input("Enter the name of the player to update: ")

    i = find_player(team, search_term)

    if i == -1:
        print("No player found.")
        return None

    player = team[i]

    display_player_details(player)

    return player


def manage_player_status(team):
    """Select a player and update his status."""

    player = select_player_to_update(team)

    # Do not update a player when the search returns no match.
    if player is not None:
        update_player_status(player)
