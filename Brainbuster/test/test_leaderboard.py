from logic.leaderboard_logic import get_leaderboard

leaderboard = get_leaderboard()

print()
print("🏆 BRAINBUSTER LEADERBOARD 🏆")
print()

position = 1

for row in leaderboard:

    print(
        f"{position}. "
        f"{row[0]} - "
        f"{row[1]} points"
    )

    position += 1
