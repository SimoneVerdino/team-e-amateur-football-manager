"""Functions for updating player information and status."""

from players import find_player, ask_for_number, ask_for_text

# ---------- User Story 2: Update Player Information ----------


def display_player_details(player):
    """Display all information about a selected player."""

    # Print the player's current information
    print("\nPlayer information:")
    print(f"Name: {player['name']}")
    print(f"Age: {player['age']}")
    print(f"Position: {player['position']}")
    print(f"Jersey number: {player['jersey_number']}")
    print(f"Status: {player['status']}")


def select_player_to_edit(team):
    """Search for a player and select him for editing."""

    # Check if the team contains any players
    if len(team) == 0:
        print("No players available to edit")
        return None

    # Ask the manager to enter the player's name
    search_term = input("Enter the name of the player to edit: ")

    # Search for the player in the team
    i = find_player(team, search_term)

    # Check if a player was found
    if i == -1:
        print("No player found.")
        return None

    # Get the player dictionary using its position in the list
    player = team[i]

    # Display the player's current information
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

    # Update the player's dictionary with the new information
    player["name"] = new_name
    player["age"] = new_age
    player["position"] = new_position
    player["jersey_number"] = new_jersey_number

    # Confirm that the information was updated
    print("\nPlayer information updated successfully.")

    # Display the updated information
    display_player_details(player)


# ---------- Main function for User Story 2 ----------


def edit_player_information(team):
    """Search for a player and update his information."""

    # Search for a player and display his current information
    player = select_player_to_edit(team)

    # Only continue if a player was found
    if player is not None:
        update_player_information(player)


# ---------- User Story 3: Manage Player Status ----------


def update_player_status(player):
    """Ask for a new status and update the selected player."""

    # Define the valid player statuses
    valid_statuses = ["available", "injured", "suspended"]

    # Ask the manager to enter the new status
    print("\nAvailable statuses:")
    print("available")
    print("injured")
    print("suspended")

    new_status = input("Enter the new player status: ").strip().lower()

    # Check if the entered status is valid
    if new_status in valid_statuses:

        # Update the player's status
        player["status"] = new_status
        print("Player status updated successfully.")

    else:
        # Keep the previous status if the input is invalid
        print("Invalid status. The previous status remains unchanged.")

    # Display the current player information
    display_player_details(player)


def select_player_to_update(team):
    """Search for a player whose status should be updated."""

    # Check if the team contains any players
    if len(team) == 0:
        print("No players available to update")
        return None

    # Ask the manager to enter the player's name
    search_term = input("Enter the name of the player to update: ")

    # Search for the player in the team
    i = find_player(team, search_term)

    # Check if a player was found
    if i == -1:
        print("No player found.")
        return None

    # Get the selected player
    player = team[i]

    # Display the player's current information
    display_player_details(player)

    return player


def manage_player_status(team):
    """Select a player and update his status."""

    # Search for a player
    player = select_player_to_update(team)

    # Only continue if a player was found
    if player is not None:
        update_player_status(player)
