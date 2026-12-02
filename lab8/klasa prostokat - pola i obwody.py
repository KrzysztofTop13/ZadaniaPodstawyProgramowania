#Napisz klasę Prostokat z atrybutami szerokosc i wysokosc (ustawianymi w __init__).
#Dodaj metody:
#- pole() — zwraca pole prostokąta (szerokosc * wysokosc)
#- obwod() — zwraca obwód (2 * (szerokosc + wysokosc))
#- __str__() — zwraca tekst 'Prostokat(SxW)' np. 'Prostokat(5x3)'
#
#Program pobierze szerokość i wysokość od użytkownika, utworzy obiekt i wypisze:
#- Obiekt (print użyje __str__)
#- Pole
#- Obwód


class Prostokat:
    def __init__ (self, szer, wys):
        self.szer=szer
        self.wys=wys
    def pole (self):
        return self.szer*self.wys
    def obwod (self):
        return 2*(self.szer+self.wys)
    def __str__ (self):
        return f"Prostokat({self.szer}x{self.wys})"

sz=int(input())
wy=int(input())
p1=Prostokat(sz,wy)
print(p1)
print(f"Pole: {p1.pole()}")
print(f"Obwod: {p1.obwod()}")