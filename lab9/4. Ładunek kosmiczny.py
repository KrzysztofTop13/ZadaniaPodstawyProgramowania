Zaimplementuj hierarchię klas do obsługi ładunków na statku kosmicznym:

Klasa bazowa Ladunek:
- Atrybuty: nazwa (stały), _waga (prywatny)
- @property waga z getterem i setterem (setter: tylko wartości > 0, inaczej ValueError)
- info() zwraca: "Ladunek: [nazwa], Waga: [waga] kg"
- __add__: dodanie dwóch ładunków daje nowy Ladunek o nazwie "Zestaw: [n1] + [n2]" i sumie wag
- __str__ = info()

Klasa LadunekNiebezpieczny(Ladunek):
- Dodatkowy atrybut: poziom_ryzyka
- info() dodaje: " (! RYZYKO: [poziom_ryzyka] !)"

Klasa LadunekZywnosc(Ladunek):
- Dodatkowy atrybut: data_waznosci
- info() dodaje: ", wazny do: [data_waznosci]"

Program: utwórz obiekty z danych wejściowych, wypisz info o każdym, pokaż sumę dwóch.

Wejście (7 linii):
nazwa1
waga1
nazwa_nieb
waga_nieb
ryzyko
nazwa_zyw
waga_zyw
data_waz

Przykład:
Wejście:
Stal
500
Paliwo
300
wysoki
Jedzenie
100
2026-12-31
Wyjście:
Ladunek: Stal, Waga: 500 kg
Ladunek: Paliwo, Waga: 300 kg (! RYZYKO: wysoki !)
Ladunek: Jedzenie, Waga: 100 kg, wazny do: 2026-12-31
Zestaw: Stal + Paliwo, Waga: 800 kg