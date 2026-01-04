ukoly: list[dict[str, str]] = []


def hlavni_menu() -> None:
    """
    Zobrazuje hlavní menu a zpracovává volby uživatele.
    Neplatná volba vyvolá upozornění a menu se zobrazí znovu.
    """
    while True:
        print("\nSprávce úkolů - hlavní menu")
        print("1 - Přidat úkol")
        print("2 - Zobrazit úkoly")
        print("3 - Odstranit úkol")
        print("4 - Konec")

        volba = input("Zadejte volbu (1-4): ").strip()

        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("\nKonec programu.")
            return
        else:
            print("\nNeplatná volba, zkuste to prosím znovu.")


def pridat_ukol() -> None:
    """
    Umožní uživateli zadat název a popis úkolu.
    Prázdný vstup není povolen, v takovém případě se zadávání opakuje.
    """
    while True:
        nazev = input("\nZadejte název úkolu: ").strip()
        popis = input("Zadejte popis úkolu: ").strip()

        if not nazev or not popis:
            print("Zadal(a) jste prázdný vstup. Zadejte název i popis znovu.")
            continue

        ukoly.append({"nazev": nazev, "popis": popis})
        print("Úkol '" + nazev + "' byl přidán.")
        return


def zobrazit_ukoly() -> None:
    """
    Vypíše všechny uložené úkoly.
    Pokud nejsou žádné úkoly, vypíše informaci.
    """
    if not ukoly:
        print("\nNejsou evidovány žádné úkoly.")
        return

    print("\nSeznam úkolů:")
    for i, ukol in enumerate(ukoly, start=1):
        print(f"{i}. {ukol['nazev']} – {ukol['popis']}")


def odstranit_ukol() -> None:
    """
    Zobrazí úkoly a umožní uživateli zadat číslo úkolu ke smazání.
    Neplatný výběr (mimo rozsah / není číslo) vyvolá upozornění.
    """
    if not ukoly:
        print("Nejsou evidovány žádné úkoly k odstranění.")
        return

    zobrazit_ukoly()

    while True:
        volba = input("\nZadejte číslo úkolu, který chcete odstranit: ").strip()

        if not volba.isdigit():
            print("Neplatný vstup. Zadejte prosím číslo úkolu.")
            continue

        index = int(volba) - 1
        if index < 0 or index >= len(ukoly):
            print("Takový úkol neexistuje. Zkuste to prosím znovu.")
            continue

        odstraneny = ukoly.pop(index)
        print(f"Úkol '{odstraneny['nazev']}' byl odstraněn.")
        return


if __name__ == "__main__":
    hlavni_menu()
