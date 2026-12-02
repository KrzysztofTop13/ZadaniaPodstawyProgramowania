#Napisz dwie klasy:
#
#Klasa Ksiazka:
#- Atrybuty: tytul, autor, rok_wydania
#- __str__() zwraca: "[tytul] - [autor] ([rok_wydania])"
#
#Klasa Biblioteka:
#- Atrybut: ksiazki (lista obiektów Ksiazka)
#- dodaj(ksiazka) — dodaje książkę do biblioteki
#- szukaj(tytul) — zwraca książkę o podanym tytule (lub None)
#- lista() — wypisuje wszystkie książki
#
#Program powinien:
#1. Utworzyć Bibliotekę
#2. Dodać 3 książki (tytuł, autor, rok — po 3 linie na książkę)
#3. Wypisać wszystkie książki
#4. Wyszukać książkę po tytule (ostatnia linia wejścia)

class Ksiazka:
    def __init__ (self, tytul, autor, rok_wydania):
        self.tytul=tytul
        self.autor=autor
        self.rok_wydania=rok_wydania
    def __str__ (self):
        return f"{self.tytul} - {self.autor} ({self.rok_wydania})"

class Biblioteka:
    def __init__ (self):
        self.ksiazki=[]
    def dodaj(self, ksiazka):
        self.ksiazki.append(ksiazka)
    def szukaj(self, tytul):
        for ksiazka in self.ksiazki:
            if ksiazka.tytul==t_sz:
                return f"Znaleziono: {ksiazka}"
        return None
    def lista(self):
        for ksiazka in self.ksiazki:
            print(ksiazka)

B=Biblioteka()
for i in range(3):
    t=input()
    a=input()
    r=int(input())
    B.dodaj(Ksiazka(t,a,r))

B.lista()
t_sz=input()
print(B.szukaj(t_sz))
