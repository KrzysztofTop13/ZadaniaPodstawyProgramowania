#Napisz klasę Uzytkownik z:
#- Atrybut klasowy: licznik_uzytkownikow = 0
#- __init__(self, login) — zwiększa licznik
#- @staticmethod waliduj_login(login) — zwraca True jeśli login ma >= 3 znaki i zawiera tylko litery/cyfry
#- @classmethod ile_uzytkownikow(cls) — zwraca liczbę utworzonych użytkowników
#- __str__() — zwraca "Uzytkownik: [login]"
#
#Wyjaśnienie:
#- @staticmethod — metoda nie przyjmuje self ani cls. To zwykła funkcja wewnątrz klasy.
#- @classmethod — metoda przyjmuje cls (klasę) zamiast self (obiektu).
#- Atrybut klasowy jest wspólny dla wszystkich obiektów klasy.
#
#Wejście: liczba loginów N, potem N loginów.
#Dla każdego: sprawdź walidację, jeśli poprawny — utwórz użytkownika.
#Na końcu wypisz liczbę utworzonych użytkowników.
#
#Przykład:
#Wejście:
#4
#admin
#ab
#user123
#!@#
#Wyjście:
#admin - poprawny, utworzono
#ab - niepoprawny (za krotki)
#user123 - poprawny, utworzono
#!@# - niepoprawny
#Liczba uzytkownikow: 2

class Uzytkownik:
    licznik_uzytkownikow=0
    def __init__ (self, login):
        self.login=login
        Uzytkownik.licznik_uzytkownikow+=1
    @staticmethod
    def waliduj_login(login):
        if len(login)>=3 and login.isalnum():
            return True
        else:
            return False
    @classmethod
    def ile_uzytkownikow(cls):
        return cls.licznik_uzytkownikow
    def __str__ (self):
        return f"Uzytkownik: {self.login}"

users=[]
n=int(input())
for _ in range(n):
    login=input()
    if Uzytkownik.waliduj_login(login):
        a=Uzytkownik(login)
        users.append(a)
        print(f"{login} - poprawny, utworzono")
    else:
        print(f"{login} - niepoprawny")
print(f"Liczba uzytkownikow: {Uzytkownik.ile_uzytkownikow()}")

