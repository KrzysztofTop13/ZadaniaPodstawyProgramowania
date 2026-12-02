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
    nazwa, wartosc = input().split(" ")
    wartosc = float(wartosc)
    czujnik=Czujnik(nazwa, wartosc)
    print(czujnik)
    pom.append(czujnik)
print(pom)
print(f"Liczba czujników: {Czujnik.liczba}")