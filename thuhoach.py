import json

players = [
    {
        "id": "CR7",
        "name": "Ronaldo",
        "matches": 20,
        "goals": 15,
        "assists": 5,
        "points": 35,
        "award": "Silver"
    },
    {
        "id": "M10",
        "name": "Messi",
        "matches": 18,
        "goals": 20,
        "assists": 8,
        "points": 48,
        "award": "Gold"
    }
]


def calculate_points_and_award(player):
    player["points"] = player["goals"] * 2 + player["assists"]

    if player["points"] > 40:
        player["award"] = "Gold"
    elif player["points"] > 20:
        player["award"] = "Silver"
    else:
        player["award"] = "Bronze"


def load_data():
    global players

    try:
        with open("data.json", "r", encoding="utf-8") as file:
            players = json.load(file)
        print("Data loaded successfully!")
    except FileNotFoundError:
        print("data.json not found!")


def save_data():
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(players, file, ensure_ascii=False, indent=4)


def display_players():
    if not players:
        print("No players found!")
        return

    print("-" * 100)
    print(
        f"{'ID':<10}"
        f"{'Name':<20}"
        f"{'Matches':<10}"
        f"{'Goals':<10}"
        f"{'Assists':<10}"
        f"{'Points':<10}"
        f"{'Award':<10}"
    )
    print("-" * 100)

    for player in players:
        print(
            f"{player['id']:<10}"
            f"{player['name']:<20}"
            f"{player['matches']:<10}"
            f"{player['goals']:<10}"
            f"{player['assists']:<10}"
            f"{player['points']:<10}"
            f"{player['award']:<10}"
        )


def add_player():
    player_id = input("Enter player ID: ")

    for player in players:
        if player["id"] == player_id:
            print("Player ID already exists!")
            return

    player_name = input("Enter player name: ")

    try:
        matches = int(input("Enter matches: "))
        goals = int(input("Enter goals: "))
        assists = int(input("Enter assists: "))

        if matches < 0 or goals < 0 or assists < 0:
            print("Values must be >= 0")
            return

    except ValueError:
        print("Invalid input!")
        return

    player = {
        "id": player_id,
        "name": player_name,
        "matches": matches,
        "goals": goals,
        "assists": assists,
        "points": 0,
        "award": ""
    }

    calculate_points_and_award(player)

    players.append(player)
    save_data()

    print("Player added successfully!")


def update_player():
    player_id = input("Enter player ID to update: ")

    for player in players:
        if player["id"] == player_id:

            try:
                player["goals"] = int(input("New goals: "))
                player["assists"] = int(input("New assists: "))

                if player["goals"] < 0 or player["assists"] < 0:
                    print("Values must be >= 0")
                    return

            except ValueError:
                print("Invalid input!")
                return

            calculate_points_and_award(player)
            save_data()

            print("Player updated successfully!")
            return

    print("Player not found!")


def delete_player():
    player_id = input("Enter player ID to delete: ")

    for player in players:
        if player["id"] == player_id:

            confirm = input("Are you sure? (Y/N): ")

            if confirm.upper() == "Y":
                players.remove(player)
                save_data()
                print("Player deleted successfully!")

            return

    print("Player not found!")


def search_player():
    keyword = input("Enter player ID or name: ").lower()

    results = []

    for player in players:
        if (
            keyword == player["id"].lower()
            or keyword in player["name"].lower()
        ):
            results.append(player)

    if not results:
        print("No matching players found!")
        return

    for player in results:
        print(player)


def sort_players():
    print("1. Sort by points (descending)")
    print("2. Sort by goals (descending)")

    choice = input("Choose: ")

    if choice == "1":
        players.sort(
            key=lambda player: player["points"],
            reverse=True
        )

    elif choice == "2":
        players.sort(
            key=lambda player: player["goals"],
            reverse=True
        )

    else:
        print("Invalid choice!")
        return

    display_players()


def award_statistics():
    gold_count = 0
    silver_count = 0
    bronze_count = 0

    for player in players:
        if player["award"] == "Gold":
            gold_count += 1

        elif player["award"] == "Silver":
            silver_count += 1

        else:
            bronze_count += 1

    print(f"Gold   : {gold_count}")
    print(f"Silver : {silver_count}")
    print(f"Bronze : {bronze_count}")


def count_players_by_award():
    award_count = {}

    for player in players:
        award = player["award"]

        if award in award_count:
            award_count[award] += 1
        else:
            award_count[award] = 1

    print("\nPlayers by award:")

    for award, count in award_count.items():
        print(f"{award}: {count}")


def show_best_and_worst_players():
    if not players:
        print("No players found!")
        return

    max_player = max(
        players,
        key=lambda player: player["points"]
    )

    min_player = min(
        players,
        key=lambda player: player["points"]
    )

    print("\nBest Player:")
    print(max_player)

    print("\nWorst Player:")
    print(min_player)


while True:
    print("\n========== FOOTBALL PLAYER MANAGEMENT ==========")
    print("1. Display Players")
    print("2. Add Player")
    print("3. Update Player")
    print("4. Delete Player")
    print("5. Search Player")
    print("6. Sort Players")
    print("7. Award Statistics")
    print("8. Count Players By Award")
    print("9. Show Best And Worst Players")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        load_data()
        display_players()

    elif choice == "2":
        add_player()

    elif choice == "3":
        update_player()

    elif choice == "4":
        delete_player()

    elif choice == "5":
        search_player()

    elif choice == "6":
        sort_players()

    elif choice == "7":
        award_statistics()

    elif choice == "8":
        count_players_by_award()

    elif choice == "9":
        show_best_and_worst_players()

    elif choice == "0":
        print("Program terminated.")
        break

    else:
        print("Invalid choice!")