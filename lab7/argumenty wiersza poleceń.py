import sys
if len(sys.argv)<4:
    print("Użycie: python3 solution.py liczba1 liczba2 operacja")
    sys.exit()
a=float(sys.argv[1])
b=float(sys.argv[2])
op=sys.argv[3]
match op:
    case "dodaj":
        wynik = a + b
    case "odejmij":
        wynik = a - b
    case "pomnoz":
        wynik = a * b
    case "podziel":
        try:
            wynik = a / b
        except ZeroDivisionError:
            print("Błąd: dzielenie przez zero")
            sys.exit()
    case _:
        print(f"Nieznana operacja: {op}")
print(f"{a} {op} {b} = {wynik}")