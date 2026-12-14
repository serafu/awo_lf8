from logic.leaderboard_logic import get_leaderboard

leaderboard = get_leaderboard()

for row in leaderboard:
    print(row)
