#Napisz klasę Termostat z prywatnym atrybutem _temperatura (początkowo 20.0) i właściwością temperatura:
#- getter zwraca aktualną temperaturę,
#- setter przyjmuje tylko wartości 5–30 (zapisuje jako float), inaczej zgłasza ValueError('Temperatura poza zakresem 5-30'),
#- deleter (del t.temperatura) przywraca 20.0 i wypisuje: Przywrócono ustawienie domyślne
#
#Program pobierze N, potem N wartości. Dla każdej spróbuje ustawić temperaturę i wypisze Ustawiono: [wartość] albo Błąd: [komunikat]. Na końcu usunie właściwość (del) i wypisze: Aktualnie: [temperatura]
#
#Wyjaśnienie:
#- @property — getter, @temperatura.setter — setter, @temperatura.deleter — deleter.
#- Instrukcja del obiekt.temperatura wywołuje deleter.
#
#Przykład:
#Wejście:
#3
#22
#35
#18
#Wyjście:
#Ustawiono: 22.0
#Błąd: Temperatura poza zakresem 5-30
#Ustawiono: 18.0
#Przywrócono ustawienie domyślne
#Aktualnie: 20.0

class Termostat:
    def __init__ (self):
        self._temperatura=20.0
    @property
    def temperatura(self):
        return self._temperatura
    @temperatura.setter
    def temperatura(self, war: float):
        if not 5<=war<=30:
            raise ValueError ("Temperatura poza zakresem 5-30")
        else:
            self._temperatura=war
    @temperatura.deleter
    def temperatura(self):
        self._temperatura=20.0
        print("Przywrócono ustawienie domyślne")
termostat=Termostat()
n=int(input())
for _ in range(n):
    war=float(input())
    try:
        termostat.temperatura = war
        print(f"Ustawiono: {war}")
    except ValueError as e:
        print(f"Błąd: {e}")
del termostat.temperatura
print(f"Aktualnie: {termostat.temperatura}")