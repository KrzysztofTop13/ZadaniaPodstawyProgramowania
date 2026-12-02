class Ksiazka:
    def __init__ (self, tytul, autor):
        self.tytul=tytul
        self.autor=autor
    def __str__ (self):
        return(f"{self.tytul} - {self.autor}")

class Biblioteka:
    def __init__ (self, ksiazki=[]):    #ksiazki to lista obiektów klasy Ksiazka
        self.ksiazki=ksiazki
    def dodaj(self, k): ##k musi byc obiektem klasy Ksiazka
        self.ksiazki.append(k)
    def szukaj(self, fraza):
        for ksiazka in self.ksiazki:
            if fraza.lower() in ksiazka.tytul.lower():
                print(f"Znaleziono: {ksiazka}")
    def wypisz_wszystkie(self):
        for ksiazka in self.ksiazki:
            print(ksiazka)

B=Biblioteka()
N=int(input())
for _ in range(N):
    t=input()
    a=input()
    B.dodaj(Ksiazka(t,a))
B.wypisz_wszystkie()
fraza=input()
B.szukaj(fraza)
