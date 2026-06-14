import random

print(" WORLD CUP 2026 SIMULATOR ")
print("Lead your country to glory!\n")


countries = ["Brazil", "Germany", "Argentina", "France", "England", "Spain", "Netherlands", "Portugal", "Italy", "Belgium"]

while True:
    country = input(f"Choose your country {countries}: ").strip().title()
    if country in countries:
        break   
    print(" Invalid country. Try again.")

strength = 65      
morale = 70        

wins_needed = 4    
wins = 0
matches = 0

print(f"\n🇺🇳 {country} enters the tournament with Strength {strength} | Morale {morale}")
print("Win 4 knockout matches to lift the trophy!\n")

while wins < wins_needed:
    matches += 1
    
    print(f"\n--- Match {matches} ---")
    print(f"Wins: {wins}/{wins_needed} | Strength: {strength} | Morale: {morale}")
    
    action = input("Command (play / train / rest / status / skip / pass / quit): ").strip().lower()
    
    if action == 'quit':
        print("You abandoned the campaign. No World Cup this time.")
        break   
    
    if action == 'skip':
        print(" You skip this match. No result recorded.")
        continue   
    
    if action == 'pass':
        pass   
        print(" You used 'pass' — no effect, but the match proceeds.")
    
    if action == 'train':
        gain = random.randint(3, 10)
        strength = min(100, strength + gain)
        morale = max(0, morale - 3)
        print(f" Training successful! Strength +{gain}, Morale -3.")
        continue   
    
    if action == 'rest':
        boost = random.randint(8, 20)
        morale = min(100, morale + boost)
        print(f" Team rested. Morale +{boost}.")
        continue   
    
    if action == 'status':
        print(f" {country.upper()} - Strength: {strength}, Morale: {morale}, Wins: {wins}")
        continue
    
    if action not in ['play', 'train', 'rest', 'status', 'skip', 'pass', 'quit']:
        print(" Unknown command. Playing match anyway (use 'play' explicitly next time).")
    
    win_chance = 0.4 + (strength / 200) + (morale / 300)
    win_chance = min(0.85, max(0.2, win_chance))  
    
    opponent_strength = random.randint(40, 90)
    
    print(f"🆚 Opponent strength: {opponent_strength}")
    print(f"📈 Your win probability: {win_chance*100:.0f}%")
    
    if random.random() < win_chance:
        wins += 1
        morale = min(100, morale + random.randint(5, 15))
        strength = min(100, strength + random.randint(1, 5))
        print(f" VICTORY! {country} wins! ({wins}/{wins_needed})")
        print(f"   Morale +, Strength +")
    else:
        morale = max(0, morale - random.randint(8, 20))
        strength = max(0, strength - random.randint(0, 5))
        print(f" DEFEAT! {country.upper()} loses.")
        print(f"   Morale --, Strength may drop slightly")
    
    if morale <= 0:
        print("\n Team morale hit zero. Players refuse to continue. Campaign over.")
        break
    if strength <= 0:
        print("\n Team strength utterly depleted. No chance to recover. Campaign over.")
        break

if wins >= wins_needed:
    print(f"\n CHAMPIONS! {country} wins the FIFA World Cup 2026 after {matches} matches! 🏆🏆🏆")
    print("Celebrate with your nation!")
elif wins < wins_needed:
    print("\n The dream ends. Better luck in 2030.")
else:
    print("\nSimulation terminated.")
    