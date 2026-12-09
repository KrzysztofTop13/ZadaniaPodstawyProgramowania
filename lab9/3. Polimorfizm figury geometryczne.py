#Napisz klasy reprezentujące figury geometryczne, każda z metodą pole() i __str__():
#
#Klasa Kolo:
#- Atrybut: promien
#- pole() = π * promien²
#- __str__() = "Kolo(r=[promien])"
#
#Klasa Kwadrat:
#- Atrybut: bok
#- pole() = bok²
#- __str__() = "Kwadrat(a=[bok])"
#
#Klasa Trojkat:
#- Atrybuty: podstawa, wysokosc
#- pole() = 0.5 * podstawa * wysokosc
#- __str__() = "Trojkat(a=[podstawa], h=[wysokosc])"
#
#Program: utwórz po jednym obiekcie (dane z wejścia: promień, bok, podstawa, wysokość — 4 linie), umieść je w liście i w pętli wypisz figurę i jej pole.
#
#Wyjaśnienie:
#- Polimorfizm (duck typing): różne obiekty reagują na tę samą metodę (pole()) na swój sposób.
#- import math; math.pi — wartość π.
#
#Przykład:
#Wejście:
#5
#4
#6
#3
#Wyjście:
#Kolo(r=5), pole: 78.54
#Kwadrat(a=4), pole: 16.00
#Trojkat(a=6, h=3), pole: 9.00

import math
class Kolo:
    def __init__ (self, promien):
        self.promien=int(promien)
    def pole(self):
        return math.pi * self.promien**2
    def __str__(self):
        return f"Kolor(r={self.promien})"

class Kwadrat:
    def __init__ (self, bok):
        self.bok=int(bok)
    def pole(self):
        return self.bok**2
    def __str__ (self):
        return f"Kwadrat(a={self.bok})"

class Trojkat:
    def __init__ (self, podstawa, wysokosc):
        self.podstawa=int(podstawa)
        self.wysokosc=int(wysokosc)
    def pole(self):
        return 0.5*(self.podstawa*self.wysokosc)
    def __str__(self):
        return f"Trojkat (a={self.podstawa}, h={self.wysokosc})"

def oblicz_pole(a):
    return a.pole()

a=int(input())
b=int(input())
c=int(input())
d=int(input())

kolo=Kolo(a)
kwadrat=Kwadrat(b)
trojkat=Trojkat(c,d)

print(f"{kolo}, pole: {oblicz_pole(kolo):.2f}")
print(f"{kwadrat}, pole: {oblicz_pole(kwadrat):.2f}")
print(f"{trojkat}, pole: {oblicz_pole(trojkat):.2f}")

