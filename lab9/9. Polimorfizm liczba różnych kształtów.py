import math
class Kolo:
    def __init__(self, promien):
        self.promien=promien
    def pole(self):
        return math.pi * r**2
    def __str__ (self):
        return f"Koło(r={self.promien})"
class Kwadrat:
    def __init__(self, bok):
        self.bok=bok
    def pole(self):
        return self.bok**2
    def __str__(self):
        return f"Kwadrat(a={self.bok})"
class Trojkat:
    def __init__(self, podstawa, wysokosc):
        self.podstawa=podstawa
        self.wysokosc=wysokosc
    def pole(self):
        return 0.5*self.wysokosc*self.podstawa
    def __str__ (self):
        return f"Trójkąt(a={self.podstawa}, h={self.wysokosc})"

def pole(ob):
    P=ob.pole()
    print(f"{ob}: pole = {P:.2f}")

r=int(input())
a1=int(input())
a2=int(input())
h=int(input())
kolo=Kolo(r)
kwadrat=Kwadrat(a1)
trojkat=Trojkat(a2,h)
pole(kolo)
pole(kwadrat)
pole(trojkat)
