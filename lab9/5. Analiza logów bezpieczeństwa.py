Napisz system analizy logów bezpieczeństwa z użyciem hierarchii klas.

Klasa bazowa SecurityLog:
- _entries (prywatna lista wpisów logów)
- _metadata (prywatna krotka: typ, poziom, id)
- add_entry(text) — dodaje wpis
- get_entries() — zwraca kopię wpisów jako krotkę
- analyze() — metoda bazowa, zwraca liczbę wpisów

Klasa FirewallLog(SecurityLog):
- analyze() — znajduje wpisy z "DENY", zlicza IP, zwraca top 3

Klasa AuthLog(SecurityLog):
- analyze() — znajduje wpisy z "FAILED", zlicza użytkowników, zwraca top 3

Program: utwórz obiekty obu klas, dodaj wpisy z wejścia, wywołaj analyze() (polimorfizm).

Wejście:
Linia 1: N (liczba wpisów firewalla)
Kolejne N linii: wpisy firewalla (format: "IP AKCJA")
Linia N+2: M (liczba wpisów auth)
Kolejne M linii: wpisy auth (format: "AKCJA USER INFO")

Przykład:
Wejście:
4
192.168.1.1 DENY
10.0.0.5 DENY
192.168.1.1 DENY
10.0.0.3 ALLOW
3
FAILED admin login
SUCCESS user1 login
FAILED admin login
Wyjście:
=== Firewall ===
Blokowane pakiety: 3
Top IP: 192.168.1.1 (2)
=== Auth ===
Nieudane logowania: 2
Top konto: admin (2)