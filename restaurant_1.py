menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50,
}


def toon_menu(gerechten):
    print("\n--- Menu ---")
    for gerecht, prijs in gerechten.items():
        print(f"- {gerecht}: €{prijs:.2f}")


def doe_bestelling(gerechten):
    keuze_gerecht = input("Wat wilt u bestellen? ").strip().lower()
    if keuze_gerecht in gerechten:
        prijs = gerechten[keuze_gerecht]
        print(f"Uw bestelling voor '{keuze_gerecht}' wordt geplaatst. Prijs: €{prijs:.2f}")
    else:
        print(f"Sorry, '{keuze_gerecht}' staat niet op het menu.")


print("Welkom bij Restaurant Ibrahim's Kitchen!")

while True:
    print("\n=== Hoofdmenu ===")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")

    keuze = input("Maak een keuze (1, 2 of 3): ").strip()

    if keuze == "1":
        toon_menu(menu)
    elif keuze == "2":
        doe_bestelling(menu)
    elif keuze == "3":
        print("Bedankt voor uw bestelling en tot ziens!")
        break
    else:
        print("Ongeldige invoer, kies 1, 2 of 3.")