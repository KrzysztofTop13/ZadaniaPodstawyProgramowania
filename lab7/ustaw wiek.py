def ustaw_wiek(tekst):
    l=int(tekst)
    if not 0<=l<=150:
        raise ValueError("Wiek poza zakresem 0-150")
    else:
        return l

tekst=input()
try:
    ustaw_wiek(tekst)
    print(f"Zapisano wiek {tekst}")
except ValueError as e:
    print(f"Błąd: {e}")
else:
    pass
finally:
    print("Koniec walidacji")
