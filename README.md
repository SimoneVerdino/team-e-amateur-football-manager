# team-e-amateur-football-manager

## Project Overview

The Amateur Football Manager is a command-line application developed in Python. It allows a team manager to maintain an amateur football team's roster, update player information, manage player availability, track statistics, and create lineups for matches.

The application uses a text-based menu and stores player information in a local text file.

This README is intended for both end users who want to understand and run the application and lecturers or project evaluators who want to understand the project's functionality, structure, and implementation.

## Project Features

- View all registered players.
- Add new players and remove existing players.
- Update player information, including name, age, position, and jersey number.
- Manage player availability statuses.
- Record and update goals, assists, and appearances.
- Create match lineups using five common formations: 4-4-2, 4-3-3, 4-2-3-1, 3-5-2, and 3-4-3.
- Prevent unavailable players from being selected for a lineup.
- Prevent the same player from being assigned more than once in a lineup.
- Save and load player data using a local text file.

## Installation and Execution

1. Download or clone the project repository.
2. Open the project folder in a terminal.
3. Run the application using `python3 main.py` (on Windows: `python main.py`).
4. Select an option from the main menu by entering the corresponding number.
5. Select 0 to exit the application and save the changes.

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main application and menu navigation |
| `players.py` | Player creation, search, validation, and roster management |
| `player_management.py` | Updating player information and availability status |
| `lineups.py` | Formation selection and lineup creation |
| `player_statistics.py` | Managing player goals, assists, and appearances |
| `storage.py` | Loading and saving player data |
| `players.txt` | Local file containing the registered players |

## Data Storage

Player information is stored in `players.txt`.

Each player is represented by eight lines containing:

1. Name
2. Position
3. Jersey number
4. Age
5. Availability status
6. Goals
7. Assists
8. Appearances

The application loads the player data when it starts and saves changes when the manager exits through menu option 0.

## User Stories

The project consists of six user stories divided between the two group members.

### Simone

#### 1. Create a Team Lineup

As a team manager, I want to create a lineup by selecting players for different positions and choosing a formation, so that I can prepare my team for a match.

**Acceptance Criteria:**

- Given the manager starts creating a lineup, when they choose a supported formation, then the application displays the positions required by that formation.
- Given a formation has been selected, when the manager assigns registered and available players to its positions, then the application displays the selected players in their assigned positions.
- Given a player has already been assigned to a position, when the manager attempts to assign the same player to another position in the same lineup, then the application prevents the duplicate assignment.
- Given the manager has created a lineup, when they request to view it, then the application displays the formation and the assigned players with their positions.
- Given the manager attempts to assign an unavailable player, when the assignment is submitted, then the application prevents the player from being selected.
- Given fewer than eleven available players are registered, when the manager attempts to create a lineup, then the application informs the manager that there are not enough available players.

**Implementation:** `select_formation()`, `display_positions()` and `create_lineup()` in `lineups.py` (menu option 5).

#### 2. Update Player Information

As a team manager, I want to update a player's personal and football-related information, such as their name, age, position, or jersey number, so that the team roster remains accurate.

**Acceptance Criteria:**

- Given the team contains registered players, when the manager selects a player to edit, then the application displays the player's current information.
- Given the manager has selected a player, when they enter valid updated information and confirm the changes, then the application saves and displays the updated information.
- Given the manager enters an invalid age, a non-numeric jersey number, or leaves a required field empty, when they submit the changes, then the application rejects the invalid input and informs the manager.
- Given the team contains no registered players, when the manager attempts to update player information, then the application displays the message "No players available to edit".

**Implementation:** `edit_player_information()` in `player_management.py` (menu option 6).

#### 3. Manage Player Status

As a team manager, I want to update a player's availability status, such as available, injured, or suspended, so that I can determine which players are eligible for selection.

**Acceptance Criteria:**

- Given the team contains registered players, when the manager selects a player and chooses a valid status, then the application updates and displays the player's status.
- Given a player's status has been updated, when the manager views that player's information, then the application displays the latest status.
- Given the manager attempts to assign a status that is not supported by the application, when they submit the change, then the application rejects the invalid status and keeps the previous status unchanged.
- Given the team contains no registered players, when the manager attempts to manage player status, then the application displays the message "No players available to update".

**Implementation:** `manage_player_status()` in `player_management.py` (menu option 7).

### Romeo

#### 4. View All Players

As a team manager, I want to see a list of all registered players, so that I can easily check who belongs to my team.

**Acceptance Criteria:**

- Given a team with 16 registered players, when the manager opens the player list, then all 16 players are displayed.
- Given a registered player "Luca Meier" with the position "Midfielder" and the jersey number 8, when the manager opens the player list, then Luca Meier is displayed with the position "Midfielder" and the jersey number 8.
- Given a team with 0 registered players, when the manager opens the player list, then the message "No players registered yet" is displayed. However, given a team with 0 registered players, the player list always remains empty.

**Implementation:** `show_all_players()` in `players.py` (menu option 1).

#### 5. Add and Remove Players

As a team manager, I want to add new players to the team and remove existing players, so that I can keep my team roster up to date.

**Acceptance Criteria:**

- Given a team with 15 players, when the manager enters the name "Luca Meier", the position "Midfielder", the jersey number 8, and a valid age for a new player, then the player is added to the team.
- Given a team with 15 players, when the manager saves the new player "Luca Meier", then the resulting team has 16 players and Luca Meier appears in the team list.
- Given an existing player named "Luca Meier" in the team, when the manager searches for "Luca" and selects him for removal, then Luca Meier is marked as the player to be removed. However, given a search term that matches no player, no player can be selected.
- Given a team with 16 players including Luca Meier, when the manager confirms the removal of Luca Meier, then the resulting team has 15 players and Luca Meier no longer appears in the team list.
- Given a team with 15 players, when the manager tries to add a new player without a name or with a non-numeric jersey number, then the input is rejected and the resulting team still has 15 players. However, given any invalid input, the team always remains unchanged.

**Implementation:** `add_new_player()` and `remove_existing_player()` in `players.py` (menu options 2 and 3). Inputs are checked with `ask_for_text()` and `ask_for_number()`, and a player is only removed after the manager confirms with "y".

#### 6. Manage Player Statistics

As a team manager, I want to manually record goals, assists, and appearances for each player and have them added to the existing totals, so that player performance can be tracked accurately over the season.

**Acceptance Criteria:**

- Given an existing player named "Luca Meier" in the team, when the manager searches for "Luca" and selects him from the results, then Luca Meier's statistics are displayed. However, given a search term that matches no player, no results are shown.
- Given Luca Meier has 3 goals, 1 assist, and 5 appearances, when the manager enters 2 goals, 1 assist, and 1 appearance, then the resulting totals are 5 goals, 2 assists, and 6 appearances. However, given entered values of 0, the existing totals always remain unchanged.
- Given Luca Meier has 5 goals, 2 assists, and 6 appearances, when the manager opens his statistics, then 5 goals, 2 assists, and 6 appearances are shown.
- Given Luca Meier has 5 goals, when the manager enters -1 or "abc" as goals, then the input is rejected with an error message and the total remains 5 goals.

**Implementation:** `manage_statistics()` in `player_statistics.py` (menu option 4). New values are checked with `ask_for_number()` and added to the existing totals by `add_statistics()`.
