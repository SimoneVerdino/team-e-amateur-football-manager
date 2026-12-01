from lineups import select_formation, display_positions, create_lineup
from players import players

def main():
    print("AMATEUR FOOTBALL MANAGER")
    print("------------------------")

    formation = select_formation()

    if formation is not None:
        display_positions(formation)
        create_lineup(formation, players)


if __name__ == "__main__":
    main()