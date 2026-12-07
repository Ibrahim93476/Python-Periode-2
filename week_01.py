print("Welcome to the Fantasy Item Shop!")
player_name = input("What is your name? ")
player_gold = 100
inventory = []

print(f"Hello {player_name}! You have {player_gold} gold.")

shop_items = ["Sword", "Shield", "Potion", "Bow"]
shop_prices = [50, 40, 20, 60]

print("\nShop items:")
for item in shop_items:
    print(f"- {item}")

while True:
    print("\n=== Fantasy Item Shop ===")
    print("1. Buy Sword (50 gold)")
    print("2. Buy Shield (40 gold)")
    print("3. Buy Potion (20 gold)")
    print("4. Buy Bow (60 gold)")
    print("5. View Inventory")
    print("6. Exit Shop")

    choice = input("What would you like to do? ")

    match choice:
        case "1":
            if player_gold >= 50:
                player_gold -= 50
                inventory.append("Sword")
                print(f"You bought a Sword! Remaining gold: {player_gold}")
            else:
                print("You don't have enough gold!")

        case "2":
            if player_gold >= 40:
                player_gold -= 40
                inventory.append("Shield")
                print(f"You bought a Shield! Remaining gold: {player_gold}")
            else:
                print("You don't have enough gold!")

        case "3":
            if player_gold >= 20:
                player_gold -= 20
                inventory.append("Potion")
                print(f"You bought a Potion! Remaining gold: {player_gold}")
            else:
                print("You don't have enough gold!")

        case "4":
            if player_gold >= 60:
                player_gold -= 60
                inventory.append("Bow")
                print(f"You bought a Bow! Remaining gold: {player_gold}")
            else:
                print("You don't have enough gold!")

        case "5":
            if len(inventory) == 0:
                print("Your inventory is empty!")
            else:
                for item in inventory:
                    print(f"- {item}")

        case "6":
            print(f"Thanks for visiting, {player_name}! You have {player_gold} gold left.")
            break

        case _:
            print("Invalid option, please try again.")