#Napisz klasę Wektor2D z atrybutami x i y (int).
#Zaimplementuj:
#- __add__(self, other) — dodawanie wektorów (x1+x2, y1+y2), zwraca nowy Wektor2D
#- __str__(self) — zwraca 'Wektor(x, y)'
#- __eq__(self, other) — porównuje wektory (x1==x2 i y1==y2)
#
#Program pobierze 4 liczby (x1, y1, x2, y2) i wypisze:
#- Wektor 1
#- Wektor 2
#- Suma wektorów


class Wektor2D:
    def __init__ (self, x, y):
        self.x=x
        self.y=y
    def __add__ (self, other):   ##skąd on wie że other też jest Wektor2D
        return Wektor2D((self.x+other.x),(self.y+other.y))
    def __str__ (self):
        return f"Wektor({self.x}, {self.y})"
    def __eq__ (self, other):
        if self.x==other.x and self.y == other.y:
            return True
        else:
            return False
x1=int(input())
y1=int(input())
x2=int(input())
y2=int(input())
w1=Wektor2D(x1,y1)
w2=Wektor2D(x2,y2)
print(w1)
print(w2)
print(w1+w2)