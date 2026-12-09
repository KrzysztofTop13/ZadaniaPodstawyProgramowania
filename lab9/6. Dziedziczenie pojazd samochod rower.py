Napisz hierarchię klas:

Klasa bazowa Pojazd:
- Atrybuty: marka, predkosc_max
- Metoda info(): zwraca 'Pojazd: {marka}, max {predkosc_max} km/h'

Klasa Samochod (dziedziczy po Pojazd):
- Dodatkowy atrybut: liczba_drzwi
- Metoda info() nadpisana: 'Samochód: {marka}, max {predkosc_max} km/h, drzwi: {liczba_drzwi}'

Klasa Rower (dziedziczy po Pojazd):
- Dodatkowy atrybut: typ (np. 'górski', 'miejski')
- Metoda info() nadpisana: 'Rower {typ}: {marka}, max {predkosc_max} km/h'

Wyjaśnienie:
- Dziedziczenie: class Samochod(Pojazd) — dziedziczy atrybuty i metody.
- super().__init__() — wywołuje konstruktor klasy nadrzędnej.
- Polimorfizm: ta sama metoda info() działa inaczej w każdej klasie.

Program pobierze dane do samochodu i roweru, utworzy obiekty i wypisze info().

Wejście:
Toyota
200
4
Trek
30
górski
Wyjście:
Samochód: Toyota, max 200 km/h, drzwi: 4
Rower górski: Trek, max 30 km/h