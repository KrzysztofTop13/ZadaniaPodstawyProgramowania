#Napisz klasę abstrakcyjną Figura z abstrakcyjnymi metodami pole() i obwod(), a następnie zaimplementuj klasy Kolo i Prostokat, które dziedziczą po Figura.
#
#Wyjaśnienie:
#- Klasa abstrakcyjna to klasa, której nie można bezpośrednio instancjonować.
#- Służy jako szablon dla klas pochodnych.
#- from abc import ABC, abstractmethod
#- class Figura(ABC):
#-     @abstractmethod
#-     def pole(self): pass
#- Klasy pochodne MUSZĄ zaimplementować wszystkie metody abstrakcyjne.
#
#Klasa Kolo:
#- pole() = π * r²
#- obwod() = 2 * π * r
#
#Klasa Prostokat:
#- pole() = a * b
#- obwod() = 2 * (a + b)
#
#Wejście: promień, bok_a, bok_b (3 linie)
#Wypisz pole i obwód każdej figury.
#
#Przykład:
#Wejście:
#5
#4
#3
#Wyjście:
#Kolo: pole=78.54, obwod=31.42
#Prostokat: pole=12, obwod=14


from abc import ABC, abstractmethod
from math import pi
class Figura(ABC):
    @abstractmethod
    def pole(self):
        pass
    @abstractmethod
    def obwod(self):
        pass

class Kolo(Figura):
    def __init__ (self, r):
        self.r=r
    def pole(self):
        return pi*self.r**2
    def obwod(self):
        return 2*pi*self.r

class Prostokat(Figura):
    def __init__ (self, a, b):
        self.a=a
        self.b=b
    def pole(self):
        return self.a*self.b
    def obwod(self):
        return 2*(self.a+self.b)

r=int(input())
a=int(input())
b=int(input())
kolo=Kolo(r)
prostokat=Prostokat(a,b)
print(f"Kolo: pole={kolo.pole():.2f}, obwod={kolo.obwod():.2f}")
print(f"Prostokat: pole={prostokat.pole():.2f}, obwod={prostokat.obwod():.2f}")