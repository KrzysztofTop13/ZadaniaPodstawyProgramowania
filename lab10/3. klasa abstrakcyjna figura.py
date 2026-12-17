#Napisz abstrakcyjną klasę bazową Figura z dwoma metodami abstrakcyjnymi:
#- pole() — zwraca pole figury
#- obwod() — zwraca obwód figury
#
#Następnie napisz dwie klasy pochodne:
#- Prostokat(a, b) — pole = a*b, obwód = 2*(a+b)
#- Kolo(r) — pole = π*r², obwód = 2*π*r (użyj math.pi)
#
#Wyjaśnienie:
#- from abc import ABC, abstractmethod
#- ABC = Abstract Base Class — klasa abstrakcyjna nie może mieć obiektów.
#- @abstractmethod — wymusza implementację metody w klasach pochodnych.
#- Jeśli klasa pochodna nie zaimplementuje metody abstrakcyjnej, Python zgłosi TypeError.
#
#Program pobierze a, b dla prostokąta i r dla koła, wypisze pola i obwody.
#
#Wejście:
#5
#3
#4
#Wyjście:
#Prostokąt: pole=15.00, obwód=16.00
#Koło: pole=50.27, obwód=25.13

from abc import ABC, abstractmethod
from math import pi

class Figura(ABC):
    @abstractmethod
    def pole(self):
        pass
    @abstractmethod
    def obwod(self):
        pass

class Prostokat(Figura):
    def __init__ (self, a, b):
        self.a=a
        self.b=b
    def pole(self):
        return self.a*self.b
    def obwod(self):
        return 2*(self.a+self.b)

class Kolo(Figura):
    def __init__ (self, r):
        self.r=r
    def pole(self):
        return pi*r**2
    def obwod(self):
        return 2*pi*r

a=int(input())
b=int(input())
r=int(input())
prostokat=Prostokat(a,b)
kolo=Kolo(r)
print(f"Kolo: pole={kolo.pole():.2f}, obwod={kolo.obwod():.2f}")
print(f"Prostokat: pole={prostokat.pole():.2f}, obwod={prostokat.obwod():.2f}")