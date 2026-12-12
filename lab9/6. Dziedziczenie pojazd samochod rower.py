#Napisz hierarchię klas:
#
#Klasa bazowa Pojazd:
#- Atrybuty: marka, predkosc_max
#- Metoda info(): zwraca 'Pojazd: {marka}, max {predkosc_max} km/h'
#
#Klasa Samochod (dziedziczy po Pojazd):
#- Dodatkowy atrybut: liczba_drzwi
#- Metoda info() nadpisana: 'Samochód: {marka}, max {predkosc_max} km/h, drzwi: {liczba_drzwi}'
#
#Klasa Rower (dziedziczy po Pojazd):
#- Dodatkowy atrybut: typ (np. 'górski', 'miejski')
#- Metoda info() nadpisana: 'Rower {typ}: {marka}, max {predkosc_max} km/h'
#
#Wyjaśnienie:
#- Dziedziczenie: class Samochod(Pojazd) — dziedziczy atrybuty i metody.
#- super().__init__() — wywołuje konstruktor klasy nadrzędnej.
#- Polimorfizm: ta sama metoda info() działa inaczej w każdej klasie.
#
#Program pobierze dane do samochodu i roweru, utworzy obiekty i wypisze info().
#
#Wejście:
#Toyota
#200
#4
#Trek
#30
#górski
#Wyjście:
#Samochód: Toyota, max 200 km/h, drzwi: 4
#Rower górski: Trek, max 30 km/h

class Pojazd:
    def __init__ (self, marka: str, predkosc_max: int):
        self.marka=marka
        self.predkosc_max=predkosc_max
    def info (self):
        return f"Pojazd: {self.marka}, max {self.predkosc_max} km/h"

class Samochod(Pojazd):
    def __init__ (self, marka: str, predkosc_max: int, liczba_drzwi: int):
        super().__init__(marka, predkosc_max)
        self.liczba_drzwi=liczba_drzwi
    def info (self):
        return super().info()+f", drzwi: {self.liczba_drzwi}"

class Rower(Pojazd):
    def __init__ (self, marka: str, predkosc_max: int, typ: str):
        super().__init__(marka, predkosc_max)
        self.typ=typ
    def info (self):
        return f"Rower {typ}: "+super().info()

def info (ob):
    return ob.info()

marka1=input()
pred1=int(input())
drzwi=int(input())
marka2=input()
pred2=int(input())
typ=input()

auto=Samochod(marka1, pred1, drzwi)
rower=Rower(marka2, pred2, typ)
print(info(auto))
print(info(rower))