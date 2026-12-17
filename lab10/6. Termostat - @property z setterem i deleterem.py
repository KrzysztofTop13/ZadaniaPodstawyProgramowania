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