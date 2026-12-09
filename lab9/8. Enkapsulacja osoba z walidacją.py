Napisz klasę Osoba z prywatnymi atrybutami _imie i _wiek.
Użyj @property i setter do kontroli dostępu:
- wiek: setter akceptuje tylko wartości 0-150. W przeciwnym razie wypisuje 'Nieprawidłowy wiek!'.
- imie: getter zwraca imię, brak settera (nie można zmienić po utworzeniu).

Program pobierze imię i wiek, utworzy obiekt, a potem wypisze dane.
Następnie spróbuje ustawić wiek na -5 i wypisze komunikat.

Wyjaśnienie:
- Enkapsulacja to ukrywanie wewnętrznej implementacji klasy.
- @property pozwala na kontrolowany dostęp do atrybutów.
- Konwencja _atrybut oznacza atrybut 'prywatny'.

Przykład:
Wejście:
Jan
25
Wyjście:
Jan, wiek: 25
Nieprawidłowy wiek!
Jan, wiek: 25