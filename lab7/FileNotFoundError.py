name=input()
try:
    with open(f"{name}", "r") as plik:
        wiersze=plik.readlines()
        print(wiersze)
except FileNotFoundError:
    print(f"Plik nie istnieje: {name}")
    open(f"{name}", "w")
    print(f"Utworzono plik: {name}")