#Napisz klasę Student z atrybutami: imie, numer_indeksu, oceny (lista ocen).
#
#Metody:
#- dodaj_ocene(ocena) — dodaje ocenę do listy
#- srednia() — zwraca średnią ocen (lub 0 jeśli brak ocen)
#- __str__() — zwraca: "Student [imie] ([numer_indeksu]), srednia: [srednia:.2f]"
#
#Program powinien:
#1. Pobrać imię i numer indeksu
#2. Pobrać liczbę ocen N, a następnie N ocen
#3. Wypisać obiekt studenta

class Student:
    def __init__ (self, imie, numer_indeksu, oceny):
        self.imie=imie
        self.numer_indeksu=numer_indeksu
        self.oceny=oceny

    def dodaj_ocene(self, ocena):
        self.oceny.append(ocena)
    def srednia(self):
        if len(self.oceny)<=0:
            pass
        else:
            return sum(self.oceny)/len(self.oceny)
    def __str__ (self):
        return(f"Student {self.imie} ({self.numer_indeksu}), srednia: {self.srednia():.2f}")

im=input()
nr=input()
N=int(input())
oceny=[]
for i in range(N):
    oceny.append(float(input()))
student1=Student(im, nr, oceny)
print(student1)