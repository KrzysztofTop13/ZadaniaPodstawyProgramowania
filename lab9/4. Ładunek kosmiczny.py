#Zaimplementuj hierarchię klas do obsługi ładunków na statku kosmicznym:
#
#Klasa bazowa Ladunek:
#- Atrybuty: nazwa (stały), _waga (prywatny)
#- @property waga z getterem i setterem (setter: tylko wartości > 0, inaczej ValueError)
#- info() zwraca: "Ladunek: [nazwa], Waga: [waga] kg"
#- __add__: dodanie dwóch ładunków daje nowy Ladunek o nazwie "Zestaw: [n1] + [n2]" i sumie wag
#- __str__ = info()
#
#Klasa LadunekNiebezpieczny(Ladunek):
#- Dodatkowy atrybut: poziom_ryzyka
#- info() dodaje: " (! RYZYKO: [poziom_ryzyka] !)"
#
#Klasa LadunekZywnosc(Ladunek):
#- Dodatkowy atrybut: data_waznosci
#- info() dodaje: ", wazny do: [data_waznosci]"
#
#Program: utwórz obiekty z danych wejściowych, wypisz info o każdym, pokaż sumę dwóch.
#
#Wejście (7 linii):
#nazwa1
#waga1
#nazwa_nieb
#waga_nieb
#ryzyko
#nazwa_zyw
#waga_zyw
#data_waz
#
#Przykład:
#Wejście:
#Stal
#500
#Paliwo
#300
#wysoki
#Jedzenie
#100
#2026-12-31
#Wyjście:
#Ladunek: Stal, Waga: 500 kg
#Ladunek: Paliwo, Waga: 300 kg (! RYZYKO: wysoki !)
#Ladunek: Jedzenie, Waga: 100 kg, wazny do: 2026-12-31
#Zestaw: Stal + Paliwo, Waga: 800 kg

class Ladunek:
    def __init__ (self, nazwa, waga):
        if waga>0:
            self.nazwa=nazwa
            self._waga=waga
        else:
            raise ValueError ("Waga musi być większa od 0")

    @property   ##co to robi tak na prawdę
    def waga(self):
         return self._waga
    
    @waga.setter
    def waga(self,war):
        if war>0:
              self._waga=war
        else:
            raise ValueError ("Waga musi być większa od 0")

    def info (self):
        return f"Ladunek: {self.nazwa}, Waga: {self._waga} kg"

    def __add__ (self, other):
        return Zestaw(f"{self.nazwa} + {other.nazwa}", self.waga+other.waga)
    def __str__ (self):
        return self.info()

class LadunekNiebezpieczny(Ladunek):
    def __init__ (self, nazwa, waga, poziom_ryzyka):
          super().__init__(nazwa, waga)
          self.poziom_ryzyka=poziom_ryzyka
    def info (self):
     return f"Ladunek: {self.nazwa}, Waga: {self._waga}, (! RYZYKO: {self.poziom_ryzyka} !)"

class LadunekZywnosc(Ladunek):
    def __init__ (self, nazwa, waga, data_waznosci):
        super().__init__(nazwa, waga)
        self.data_waznosci=data_waznosci
    def info(self):
         return f"Ladunek: {self.nazwa}, Waga: {self._waga}, wazny do: {self.data_waznosci}"

class Zestaw(Ladunek):
    def info (self):
        return f"Zestaw: {self.nazwa}, Waga: {self.waga} kg"

def informacje (ob):
     return ob.info()

nazwa1=input()
waga1=int(input())

nazwa_nieb=input()
waga_nieb=int(input())
ryzyko=input()

nazwa_zyw=input()
waga_zyw=int(input())
data_waz=input()

first=Ladunek(nazwa1, waga1)
second=LadunekNiebezpieczny(nazwa_nieb, waga_nieb, ryzyko)
third=LadunekZywnosc(nazwa_zyw, waga_zyw, data_waz)
print(informacje(first))
print(informacje(second))
print(informacje(third))
print(first+second)
          
