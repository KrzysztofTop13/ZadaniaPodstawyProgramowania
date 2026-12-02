#Napisz klasę Prostokat z atrybutami szerokosc i wysokosc, metodami:
#- pole() — zwraca pole prostokąta (szerokosc * wysokosc)
#- obwod() — zwraca obwód prostokąta (2 * (szerokosc + wysokosc))
#- __str__() — zwraca tekst: "Prostokat [szerokosc]x[wysokosc]"
#
#Program powinien pobrać od użytkownika szerokość i wysokość, utworzyć obiekt i wypisać:
#1. Obiekt (używając print — wywoła __str__)
#2. Pole
#3. Obwód

class Prostokat:
    def __init__ (self,szerokosc,wysokosc):
        self.szerokosc=int(szerokosc)
        self.wysokosc=int(wysokosc)
    def pole(self):
        return self.szerokosc*self.wysokosc
    def obwod(self):
        return 2*(self.wysokosc+self.szerokosc)
    def __str__(self):
        return f"Prostokat {self.szerokosc}x{self.wysokosc}"

szer=input()
wys=input()
p1=Prostokat(szer, wys)
print(p1.pole())
print(p1.obwod())
print(p1)