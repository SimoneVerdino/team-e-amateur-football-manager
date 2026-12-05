from lineups import select_formation, display_positions, create_lineup
from players import players, show_all_players
from players import add_new_player, remove_existing_player
from player_statistics import manage_statistics
from storage import save_players
from player_management import edit_player_information, manage_player_status


def show_menu():
    """Print the main menu."""
    print()
    print("AMATEUR FOOTBALL MANAGER")
    print("------------------------")
    print("1. View all players")
    print("2. Add a player")
    print("3. Remove a player")
    print("4. Manage player statistics")
    print("5. Create a lineup")
    print("6. Update player information")
    print("7. Manage player status")
    print("0. Exit")


def main():
    """Show the menu again and again until the user chooses 0."""
    choice = ""
    while choice != "0":
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_all_players(players)
        elif choice == "2":
            add_new_player(players)
        elif choice == "3":
            remove_existing_player(players)
        elif choice == "4":
            manage_statistics(players)
        elif choice == "5":
            formation = select_formation()
            if formation is not None:
                display_positions(formation)
                create_lineup(formation, players)
        elif choice == "6":
            edit_player_information(players)
        elif choice == "7":
            manage_player_status(players)
        elif choice != "0":
            print("Invalid option, please choose 0 to 7.")
    # Save all changes in the file before the program ends
    save_players(players)
    print("Players saved.")
    print("Goodbye!")


if __name__ == "__main__":
    main()
