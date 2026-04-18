hero_roster = [
        ["Layla", "Marksman"],
        ["Tigreal", "Tank"],
        ["Gusion", "Assassin"],
        ["Kagura", "Mage"],
        ["Chou", "Fighter"],
    ]

ranking = ["warrior", "elite", "master", "grandmaster", "epic", "legend", "mythic"]

ign = input("In-game Name (IGN): ").strip().replace(" ", "")
while True:
    rank = input("Current Rank: ").lower().strip().replace(" ", "")
    
    if rank in ranking:
        break

    else:
        print("Invalid ranking.\n")

print(f"\n{'=' * 50}")
print(f"{' ':>10}MOBILE LEGENDS -- HERO ROSTER{' ':<10}")
print("=" * 50)

for hero_num in range(len(hero_roster)):
    print(f"{hero_num + 1}. {hero_roster[hero_num][0]:<10} [{hero_roster[hero_num][1]}]")

print(f"{'=' * 50}")