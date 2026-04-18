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

matches_played = 0
wins = 0
losses = 0
best_kda = 0
best_hero_num = 0
chosen_heroes = []
match_kda = []
match_result = []
performance = []

for match_num in range(1, 5):
    print(f"\n{'-' * 3} MATCH {match_num} {'-' * 3}")
    hero_num = int(input("Hero number (0 to skip): "))

    if hero_num >= 0 and hero_num <= 5:
        if hero_num == 0:
            continue
        
        else:
            matches_played += 1
            chosen_heroes.append(hero_roster[hero_num - 1][0])
            kills = int(input("Kills: "))
            deaths = int(input("Deaths: "))
            if deaths == 0:
                deaths = 1
            assists = int(input("Assists: "))
            kda = float((kills + assists) / deaths)
            match_kda.append(kda)
                
            while True:
                result = input("Result (W/L): ").lower().strip().replace(" ", "")
                if result == "w":
                    wins += 1
                    match_result.append("WIN")
                    break

                elif result == "l":
                    losses += 1
                    match_result.append("LOSS")
                    break

                else:
                    print("Invalid result.\n")
        
        if kda >= 5 and result == "w":
            performance.append("DOMINATION!")
        
        elif kda >= 5 and result == "l":
            performance.append("Carried Hard")

        elif kda < 5 and result == "w":
            performance.append("Team Effort")

        else:
            performance.append("Better Luck Next Game")

    else:
        print("Invalid hero selection.")
                
print(f"\n{'=' * 50}")
print(f"{' ':>10}{ign} -- MATCH LOG ({rank.title()}){' ':<10}")
print("=" * 50)
        
for heroes_used in range(len(chosen_heroes)):
    print(f"[{heroes_used + 1}] {chosen_heroes[heroes_used]:<10}| KDA: {match_kda[heroes_used]:<6.2f}| {match_result[heroes_used]:<5}| {performance[heroes_used]}")

print("-" * 50)
print(f"Matches Played : {matches_played}")
print(f"Wins : {wins:<2}| {'Losses':>6} : {losses}")

if matches_played > 0:
    win_rate = wins / matches_played * 100
    print(f"{'Win Rate':<14} : {int(win_rate)}%")

else:
    print(f"{'Win Rate':<14} : 0%")

for kda_num in range(len(match_kda)):
    if match_kda[kda_num] > best_kda:
        best_kda = match_kda[kda_num]
        best_hero_num = kda_num

if matches_played > 0:
    best_match = f"[{best_hero_num + 1}] {chosen_heroes[best_hero_num]} (KDA: {best_kda:.2f})"

else:
    best_match = "None"

print(f"{'Best Match':<14} : {best_match}")
print("=" * 50)