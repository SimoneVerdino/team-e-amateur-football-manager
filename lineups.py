from players import ask_for_number

# Supported formations
FORMATIONS = {
    "442": [
        "Goalkeeper",
        "Right Back",
        "Centre Back",
        "Centre Back",
        "Left Back",
        "Right Midfielder",
        "Centre Midfielder",
        "Centre Midfielder",
        "Left Midfielder",
        "Striker",
        "Striker"
    ],

    "433": [
        "Goalkeeper",
        "Right Back",
        "Centre Back",
        "Centre Back",
        "Left Back",
        "Centre Midfielder",
        "Holding Midfielder",
        "Centre Midfielder",
        "Right Winger",
        "Striker",
        "Left Winger"
    ],

    "4231": [
        "Goalkeeper",
        "Right Back",
        "Centre Back",
        "Centre Back",
        "Left Back",
        "Holding Midfielder",
        "Holding Midfielder",
        "Attacking Midfielder",
        "Right Winger",
        "Striker",
        "Left Winger"
    ],
    
    "352": [
        "Goalkeeper",
        "Right Centre Back",
        "Centre Back",
        "Left Centre Back",
        "Right Wing Back",
        "Right Centre Midfielder",
        "Holding Midfielder",
        "Left Centre Midfielder",
        "Left Wing Back",
        "Striker",
        "Striker"
    ],

    "343": [
        "Goalkeeper",
        "Right Centre Back",
        "Centre Back",
        "Left Centre Back",
        "Right Wing Back",
        "Right Centre Midfielder",
        "Left Centre Midfielder",
        "Left Wing Back",
        "Right Winger",
        "Striker",
        "Left Winger"
    ]
}


def display_formations():
    print("Available formations:")

    for formation in FORMATIONS:
        print(formation)


def select_formation():
    display_formations()

    formation = input("Choose a formation: ")

    if formation in FORMATIONS:
        return formation

    print("Invalid formation.")
    return None


def display_positions(formation):
    print(f"\nFormation: {formation}")
    print("Required positions:")

    for position in FORMATIONS[formation]:
        print(f"- {position}")

def create_lineup(formation, players):
    """Create a lineup by assigning players to the required positions."""

    # Check if there are enough players
    if len(players) < 11:
        print("Not enough registered players to create a lineup.")
        return

    # Display all registered players with a number
    print("\nRegistered players:")

    # Go through the player list and display each player's number and name
    for i in range(len(players)):
        print(f"{i + 1}. {players[i]['name']}")

    # Create an empty list to store the selected players
    selected_players = []

    # Create an empty list to store the lineup assignments
    lineup = []

    # Go through every required position in the selected formation
    for position in FORMATIONS[formation]:

        # Ask the manager to select a player for this position
        while True:
            player_number = ask_for_number(
                f"\nChoose a player for {position}: ",
                1,
                len(players)
            )

            # Get the selected player from the player list
            selected_player = players[player_number - 1]

            # Check if the player has already been selected
            if selected_player in selected_players:
                print("This player has already been selected. Choose another player.")
            else:
                break

        # Add the selected player to the list of selected players
        selected_players.append(selected_player)

        # Store the position and the selected player together
        lineup.append({
            "position": position,
            "player": selected_player
        })

    # Display the completed lineup
    print(f"\nCompleted lineup - Formation: {formation}")

    # Go through all lineup assignments
    for assignment in lineup:

        # Display the position and the assigned player's name
        print(f"{assignment['position']}: {assignment['player']['name']}")