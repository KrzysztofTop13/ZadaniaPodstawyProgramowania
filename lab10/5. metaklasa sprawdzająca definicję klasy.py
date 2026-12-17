#Napisz metaklasę WymaganeAtrybuty (dziedziczącą po type), która w metodzie __new__ sprawdza, czy definiowana klasa ma atrybuty jednostka i zakres. Jeśli któregoś brakuje, zgłasza TypeError z komunikatem: Klasa [nazwa] nie ma atrybutu: [atrybut]. Klasę bazową o nazwie Czujnik pomija (nie sprawdza).
#
#Następnie:
#1. Zdefiniuj klasę bazową Czujnik(metaclass=WymaganeAtrybuty).
#2. Zdefiniuj poprawną klasę Termometr(Czujnik) z atrybutami jednostka = '°C' i zakres = (-40, 125) i wypisz: Klasa Termometr utworzona
#3. W bloku try spróbuj zdefiniować klasę Higrometr(Czujnik), która ma tylko jednostka = '%'. Przechwyć TypeError i wypisz: Błąd definicji klasy: [komunikat]
#4. Utwórz obiekt Termometr i wypisz: Termometr: jednostka °C, zakres (-40, 125)
#
#Wyjaśnienie:
#- Metaklasa działa w chwili DEFINIOWANIA klasy, a nie tworzenia obiektu.
#- __new__(mcs, name, bases, namespace): namespace to słownik atrybutów klasy; na końcu zwróć super().__new__(mcs, name, bases, namespace).
#
#Program nie pobiera danych.

class WymaganeAtrybuty(type):
    def __new__ (mcs, name, bases, namespace):
        if name != "Czujnik":
            for atrybut in ["jednostka", "zakres"]:
                if atrybut not in namespace:
                    raise TypeError (f"Klasa {name} nie ma atrybutu: {atrybut}")
        return super().__new__(mcs, name, bases, namespace)
    
class Czujnik(metaclass=WymaganeAtrybuty):
    pass

class Termometr(Czujnik):
    jednostka="°C"
    zakres=(-40,125)
print("Klasa Termometr utworzona")

try:
    class Higrometr(Czujnik):
        jednostka="%"
except TypeError as e:
    print(f"Błąd definicji klasy: {e}")

termometr=Termometr()
print(f"Termometr: jednostka {termometr.jednostka}, zakres {termometr.zakres}")