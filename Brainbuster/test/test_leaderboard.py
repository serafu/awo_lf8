from logic.leaderboard_logic import get_leaderboard

leaderboard = get_leaderboard()

print()
print("🏆" * 10)
print(" BRAINBUSTER LEADERBOARD ")
print("🏆" * 10)
print()

medals = ["🥇", "🥈", "🥉"]

for index, row in enumerate(leaderboard):

    if index < 3:
        medal = medals[index]
    else:
        medal = "🏅"

    print(
        f"{medal} "
        f"{row[0]} - "
        f"{row[1]} points"
    )

print()
print("🏆" * 10)
