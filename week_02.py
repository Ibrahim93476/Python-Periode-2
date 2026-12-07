print("Welcome to the Fantasy Item Shop!")
player_name = input("What is your name? ")
player_gold = 100
inventory = []

print(f"Hello {player_name}! You have {player_gold} gold.")

shop_items = ["Sword", "Shield", "Potion", "Bow"]
shop_prices = [50, 40, 20, 60]


def show_menu():
    print("\n=== Fantasy Item Shop ===")
    for i in range(len(shop_items)):
        print(f"{i + 1}. Buy {shop_items[i]} ({shop_prices[i]} gold)")
    print("5. View Inventory")
    print("6. Exit Shop")


def show_inventory():
    if len(inventory) == 0:
        print("Your inventory is empty!")
    else:
        print("Your inventory:")
        for item in inventory:
            print(f"- {item}")


def can_buy(gold, price):
    return gold >= price


def buy_item(gold, inv, item_name, price):
    if can_buy(gold, price):
        gold -= price
        inv.append(item_name)
        print(f"You bought a {item_name}! Remaining gold: {gold}")
    else:
        print("You don't have enough gold!")
    return gold


while True:
    show_menu()
    choice = input("What would you like to do? ")

    match choice:
        case "1" | "2" | "3" | "4":
            index = int(choice) - 1
            player_gold = buy_item(
                player_gold,
                inventory,
                shop_items[index],
                shop_prices[index],
            )
        case "5":
            show_inventory()
        case "6":
            print(f"Thanks for visiting, {player_name}! You have {player_gold} gold left.")
            break
        case _:
            print("Invalid option, please try again.")