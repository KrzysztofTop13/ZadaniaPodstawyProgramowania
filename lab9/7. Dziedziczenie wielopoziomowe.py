#Napisz hierarchię klas:
#
#Klasa Osoba:
#- Atrybuty: imie, nazwisko
#- __str__: '{imie} {nazwisko}'
#
#Klasa Pracownik(Osoba):
#- Dodatkowy atrybut: stanowisko
#- Metoda info(): '{imie} {nazwisko} - {stanowisko}'
#
#Klasa Kierownik(Pracownik):
#- Dodatkowy atrybut: dzial
#- Metoda info(): '{imie} {nazwisko} - {stanowisko}, kierownik działu: {dzial}'
#
#Program pobierze dane i utworzy Kierownika, wypisując jego info().
#Sprawdź isinstance(): czy Kierownik jest Osobą i Pracownikiem.
#
#Wejście:
#Jan
#Kowalski
#Inżynier
#IT
#Wyjście:
#Jan Kowalski - Inżynier, kierownik działu: IT
#Czy Kierownik jest Osobą? True
#Czy Kierownik jest Pracownikiem? True

class Osoba:
    def __init__ (self, imie, nazwisko):
        self.imie=imie
        self.nazwisko=nazwisko
    def __str__ (self):
        return f"{imie} {nazwisko}"
class Pracownik(Osoba):
    def __init__ (self, imie, nazwisko, stanowisko):
        super().__init__(imie, nazwisko)
        self.stanowisko=stanowisko
    def info (self):
        return f"{self.imie} {self.nazwisko} - {self.stanowisko}"
class Kierownik(Pracownik):
    def __init__(self, imie, nazwisko, stanowisko, dzial):
        super().__init__(imie, nazwisko, stanowisko)
        self.dzial=dzial
    def info(self):
        return super().info() + f", kierownik działu: {self.dzial}"

imie=input()
naz=input()
stanowisko=input()
dzial=input()
kierownik = Kierownik(imie, naz, stanowisko, dzial)
print(kierownik.info())
print("Czy Kierownik jest Osobą?",isinstance(kierownik,Osoba))
print("Czy Kierownik jest Pracownikiem?", isinstance(kierownik,Pracownik))