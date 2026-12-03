
import json
import time
from datetime import datetime
from rooms import room1, room2, room3, room4


# Player class
class Player:
    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.escape_time = 0

    # Add 10 seconds penalty
    def add_penalty(self):
        self.penalties += 10


# Leaderboard file
LEADERBOARD_FILE = "leaderboard.json"


# Load leaderboard
def load_leaderboard():
    try:
        with open(LEADERBOARD_FILE, "r") as file:
            data = json.load(file)

            if not isinstance(data, list):
                return []

            return data

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, TypeError):
        print("Leaderboard file contains invalid data.")
        return []


# Save leaderboard
def save_leaderboard(player):
    leaderboard = load_leaderboard()

    record = {
        "name": player.name,
        "escape_time": player.escape_time,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    leaderboard.append(record)

    # Sort by fastest escape time
    leaderboard.sort(key=lambda x: x["escape_time"])

    # Keep only five fastest players
    leaderboard = leaderboard[:5]

    with open(LEADERBOARD_FILE, "w") as file:
        json.dump(leaderboard, file, indent=4)


# Display leaderboard
def view_leaderboard():
    leaderboard = load_leaderboard()

    print("\n===== LEADERBOARD =====")

    if not leaderboard:
        print("No scores available.")
        return

    print("Rank  Name       Time      Date")

    for i, player in enumerate(leaderboard, start=1):
        print(
            i,
            player["name"],
            str(player["escape_time"]) + " s",
            player["date"]
        )


# Start game
def start_game():
    print("\n===== START GAME =====")

    name = input("Enter your name: ").strip()

    if name.lower() == "quit":
        print("Game cancelled.")
        return

    if name == "":
        print("Name cannot be empty.")
        return

    player = Player(name)

    # Start timer after entering name
    start_time = time.time()

    rooms = [room1, room2, room3, room4]

    for room in rooms:
        result = room(player.add_penalty)

        if result is None:
            print("\nGame ended. No score saved.")
            return

    # Calculate escape time
    end_time = time.time()

    actual_time = int(end_time - start_time)
    player.escape_time = actual_time + player.penalties

    print("\n===== YOU ESCAPED! =====")
    print("Player:", player.name)
    print("Time:", actual_time, "seconds")
    print("Penalty:", player.penalties, "seconds")
    print("Escape time:", player.escape_time, "seconds")

    # Save score
    try:
        save_leaderboard(player)
        print("Score saved successfully!")

    except OSError:
        print("Error: Could not save leaderboard.")


# Main menu
def main():
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            start_game()

        elif choice == "2":
            view_leaderboard()

        elif choice == "3":
            print("Thank you for playing LogicVault!")
            break

        else:
            print("Invalid choice. Please try again.")


# Run program
if __name__ == "__main__":
    main()
