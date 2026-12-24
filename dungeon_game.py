import random

player_hp = 100
player_mana = 50
inventory = ["Health Potion", "Mana Potion", "Bomb"]

enemies = [
    ("Shadow Goblin", 60, 8, 15),
    ("Iron Golem", 95, 12, 20),
    ("Cyber Dragon (BOSS)", 140, 16, 26)
]

print("🏰 Welcome to the Python Dungeon! Defeat all 3 floors to win.")

for level, (enemy_name, enemy_hp, min_dmg, max_dmg) in enumerate(enemies, start=1):
    print(f"\n================ FLOOR {level}: {enemy_name} ================")
    
    while player_hp > 0 and enemy_hp > 0:
        print(f"\n❤️ HP: {player_hp}/100 | 🔵 Mana: {player_mana}/50 | 🎒 Bag: {inventory}")
        print(f"👾 {enemy_name} HP: {enemy_hp}")
        move = input("Move — [1] Slash  [2] Fireball (20 Mana)  [3] Use Item: ")

        if move == "1":
            dmg = random.randint(18, 28)
            enemy_hp -= dmg
            player_mana = min(50, player_mana + 5)
            print(f"⚔️ You slashed for {dmg} damage! (+5 Mana)")

        elif move == "2":
            if player_mana >= 20:
                player_mana -= 20
                dmg = random.randint(35, 50)
                enemy_hp -= dmg
                print(f"🔥 FIREBALL! You blasted {enemy_name} for {dmg} damage!")
            else:
                print("❌ Not enough Mana! You wasted your turn.")

        elif move == "3":
            if not inventory:
                print("🎒 Your bag is empty!")
            else:
                item = input(f"Type exact item name {inventory}: ").strip().title()
                if item in inventory:
                    inventory.remove(item)
                    if item == "Health Potion":
                        player_hp = min(100, player_hp + 45)
                        print("💚 Drank Health Potion! Restored 45 HP.")
                    elif item == "Mana Potion":
                        player_mana = min(50, player_mana + 35)
                        print("🔵 Drank Mana Potion! Restored 35 Mana.")
                    elif item == "Bomb":
                        enemy_hp -= 40
                        print("💣 Threw a Bomb! Dealt 40 instant damage!")
                else:
                    print("❌ Item not found in bag! Lost your turn.")
        else:
            print("❌ Invalid move! You hesitated.")

        if enemy_hp > 0:
            enemy_dmg = random.randint(min_dmg, max_dmg)
            player_hp -= enemy_dmg
            print(f"💥 {enemy_name} hits you for {enemy_dmg} damage!")

    if player_hp <= 0:
        print(f"\n💀 You fell on Floor {level} to the {enemy_name}. Game Over!")
        break
    else:
        print(f"\n🎉 Floor {level} cleared! You found a Health Potion!")
        inventory.append("Health Potion")
        player_mana = min(50, player_mana + 15)

if player_hp > 0:
    print("\n🏆 CHAMPION! You cleared all 3 floors and conquered the dungeon!")
