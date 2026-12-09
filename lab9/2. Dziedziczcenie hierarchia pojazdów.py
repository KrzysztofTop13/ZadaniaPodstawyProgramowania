#Napisz hierarchię klas:
#
#Klasa bazowa Pojazd:
#- Atrybuty: marka, rok_produkcji
#- Metoda info() zwraca: "Pojazd: [marka], rok: [rok_produkcji]"
#
#Klasa Samochod (dziedziczy po Pojazd):
#- Dodatkowy atrybut: liczba_drzwi
#- Nadpisana metoda info() dodaje: ", drzwi: [liczba_drzwi]"
#
#Klasa Motocykl (dziedziczy po Pojazd):
#- Dodatkowy atrybut: typ (np. "sportowy", "cruiser")
#- Nadpisana metoda info() dodaje: ", typ: [typ]"
#
#Program: utwórz listę pojazdów, wypisz info o każdym — to samo wywołanie info() daje różne wyniki (polimorfizm).

Wejście (6 linii):
marka1
rok1
drzwi
marka2
rok2
typ
Wyjście — info dla samochodu i motocykla.


class Pojazd:
    def __init__ (self, marka, rok_prod):
        self.marka=marka
        self.rok_produkcji=rok_prod
    def info(self):
        return f"Pojazd: {self.marka}, rok: {self.rok_produkcji}"

class Samochod(Pojazd):
    def __init__ (self, marka, rok_produkcji, liczba_drzwi):
        super().__init__(marka, rok_produkcji)
        self.liczba_drzwi=liczba_drzwi
    def info(self):
        return super().info()+f", drzwi: {self.liczba_drzwi}"

class Motocykl(Pojazd):
    def __init__(self, marka, rok_produkcji, typ):
        super().__init__(marka, rok_produkcji)
        self.typ = typ
    def info(self):
        return super().info() + f", typ: {self.typ}"

def informacje (obiekt):
    return obiekt.info()

marka1=input()
rok1=int(input())
drzwi=int(input())
auto=Samochod(marka1, rok1, drzwi)
marka2=input()
rok2=int(input())
typ=input()
moto=Motocykl(marka2, rok2, typ)

print(informacje(auto))
print(informacje(moto))

