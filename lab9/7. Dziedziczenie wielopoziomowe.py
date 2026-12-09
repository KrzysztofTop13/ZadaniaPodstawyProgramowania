Napisz hierarchię klas:

Klasa Osoba:
- Atrybuty: imie, nazwisko
- __str__: '{imie} {nazwisko}'

Klasa Pracownik(Osoba):
- Dodatkowy atrybut: stanowisko
- Metoda info(): '{imie} {nazwisko} - {stanowisko}'

Klasa Kierownik(Pracownik):
- Dodatkowy atrybut: dzial
- Metoda info(): '{imie} {nazwisko} - {stanowisko}, kierownik działu: {dzial}'

Program pobierze dane i utworzy Kierownika, wypisując jego info().
Sprawdź isinstance(): czy Kierownik jest Osobą i Pracownikiem.

Wejście:
Jan
Kowalski
Inżynier
IT
Wyjście:
Jan Kowalski - Inżynier, kierownik działu: IT
Czy Kierownik jest Osobą? True
Czy Kierownik jest Pracownikiem? True