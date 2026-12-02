#Napisz klasę Wektor2D reprezentującą wektor w przestrzeni 2D z atrybutami x i y.
#
#Zaimplementuj:
#- __init__(self, x, y) — konstruktor
#- __str__(self) — zwraca "Wektor(x, y)"
#- __add__(self, other) — przeciążenie operatora +, zwraca nowy Wektor2D będący sumą dwóch wektorów
#- dlugosc(self) — zwraca długość wektora (sqrt(x² + y²))
#
#Wyjaśnienie:
#- Przeciążanie operatorów pozwala definiować, jak obiekty reagują na standardowe operatory.
#- __add__ jest wywoływany, gdy użyjemy operatora + na obiektach klasy.
#- import math; math.sqrt() oblicza pierwiastek kwadratowy.
#
#Program powinien pobrać współrzędne dwóch wektorów i wypisać ich sumę oraz długości.


from math import sqrt
class Wektor2D:
    def __init__ (self, x, y):
        self.x=x
        self.y=y
    def __str__(self):
        return f"Wektor({self.x}, {self.y})"
    def __add__(self, other):
        return Wektor2D(self.x+other.x,self.y+other.y)
    def dlugosc(self):
        return sqrt((self.x)**2+(self.y)**2)
x1=int(input())
y1=int(input())
x2=int(input())
y2=int(input())
w1=Wektor2D(x1, y1)
w2=Wektor2D(x2, y2)
print(f"{w1}, dlugosc: {w1.dlugosc():.2f}")
print(f"{w2}, dlugosc: {w2.dlugosc():.2f}")
print(f"Suma: {(w1+w2)}, dlugosc: {(w1+w2).dlugosc():.2f}")