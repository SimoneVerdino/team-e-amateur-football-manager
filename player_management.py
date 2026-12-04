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