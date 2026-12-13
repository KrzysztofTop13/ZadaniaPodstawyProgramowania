#Napisz klasę Osoba z prywatnymi atrybutami _imie i _wiek.
#Użyj @property i setter do kontroli dostępu:
#- wiek: setter akceptuje tylko wartości 0-150. W przeciwnym razie wypisuje 'Nieprawidłowy wiek!'.
#- imie: getter zwraca imię, brak settera (nie można zmienić po utworzeniu).
#
#Program pobierze imię i wiek, utworzy obiekt, a potem wypisze dane.
#Następnie spróbuje ustawić wiek na -5 i wypisze komunikat.
#
#Wyjaśnienie:
#- Enkapsulacja to ukrywanie wewnętrznej implementacji klasy.
#- @property pozwala na kontrolowany dostęp do atrybutów.
#- Konwencja _atrybut oznacza atrybut 'prywatny'.
#
#Przykład:
#Wejście:
#Jan
#25
#Wyjście:
#Jan, wiek: 25
#Nieprawidłowy wiek!
#Jan, wiek: 25

class Osoba:
    def __init__(self, imie, wiek):
        self._imie=imie
        self._wiek=wiek
    def __str__ (self):
        return f"{self._imie}, wiek: {self._wiek}"
    @property
    def imie (self):
        return self._imie
    @property
    def wiek (self):
        return self._wiek
    @wiek.setter
    def wiek (self, war):
        if war<0 or war>150:
            print("Nieprawidłowy wiek!")
        else:
            self._wiek=war


imie=input()
wiek=int(input())
ludzik=Osoba(imie, wiek)
print(ludzik)
ludzik.wiek=-5
print(ludzik)
    