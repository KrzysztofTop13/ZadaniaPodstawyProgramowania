class Czujnik:
    liczba=0
    def __init__ (self, nazwa, wartosc):
        self.nazwa=nazwa
        self.wartosc=float(wartosc)
        Czujnik.liczba+=1
    def __str__ (self):
        return f"Czujnik {self.nazwa}: {self.wartosc}"
    def __repr__ (self):
        return f"Czujnik('{self.nazwa}', {self.wartosc})"
pom=[]
N=int(input())
for _ in range(N):
    nazwa = input()
    wartosc = float(input())
    pom1=Czujnik(nazwa,wartosc)
    print(pom1)
    pom.append(pom1.__repr__())
print(pom)
print(f"Liczba czujników: {Czujnik.liczba}")