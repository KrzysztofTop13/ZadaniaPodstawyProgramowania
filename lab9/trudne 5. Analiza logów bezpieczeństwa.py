#Napisz system analizy logów bezpieczeństwa z użyciem hierarchii klas.
#
#Klasa bazowa SecurityLog:
#- _entries (prywatna lista wpisów logów)
#- _metadata (prywatna krotka: typ, poziom, id)
#- add_entry(text) — dodaje wpis
#- get_entries() — zwraca kopię wpisów jako krotkę
#- analyze() — metoda bazowa, zwraca liczbę wpisów
#
#Klasa FirewallLog(SecurityLog):
#- analyze() — znajduje wpisy z "DENY", zlicza IP, zwraca top 3
#
#Klasa AuthLog(SecurityLog):
#- analyze() — znajduje wpisy z "FAILED", zlicza użytkowników, zwraca top 3
#
#Program: utwórz obiekty obu klas, dodaj wpisy z wejścia, wywołaj analyze() (polimorfizm).
#
#Wejście:
#Linia 1: N (liczba wpisów firewalla)
#Kolejne N linii: wpisy firewalla (format: "IP AKCJA")
#Linia N+2: M (liczba wpisów auth)
#Kolejne M linii: wpisy auth (format: "AKCJA USER INFO")
#
#Przykład:
#Wejście:
#4
#192.168.1.1 DENY
#10.0.0.5 DENY
#192.168.1.1 DENY
#10.0.0.3 ALLOW
#3
#FAILED admin login
#SUCCESS user1 login
#FAILED admin login
#Wyjście:
#=== Firewall ===
#Blokowane pakiety: 3
#Top IP: 192.168.1.1 (2)
#=== Auth ===
#Nieudane logowania: 2
#Top konto: admin (2)

class SecurityLog:
    def __init__ (self):
        self._entries=[]
        self._metadata=()
    def add_entry(self, text):
        self._entries.append(text)
    def get_entries(self):
        return tuple(self._entries)
    def analyze(self):
        return len(self._entries)

class FirewallLog(SecurityLog):
    def analyze(self):
        pom={}
        suma=0
        for wpis in self._entries:
            if "DENY" in wpis:
                suma+=1
                ip, akcja = wpis.split(' ')
                if ip in pom:
                    pom[ip]+=1
                else:
                    pom[ip]=1
        w = dict(sorted(pom.items(), key=lambda x: x[1], reverse=True))
        top3=list(w.items())[:3]
        return suma, top3
class AuthLog(SecurityLog):
    def analyze(self):
        pom={}
        suma=0
        for wpis in self._entries:
            if "FAILED" in wpis:
                suma+=1
                akcja, user, info = wpis.split(" ")
                if user in pom:
                    pom[user]+=1
                else:
                    pom[user]=1
        w=dict(sorted(pom.items(), key=lambda x: x[1], reverse=True))
        top3=list(w.items())[:3]
        return suma, top3

def analyze(ob):
    return ob.analyze()

a=FirewallLog()
n=int(input())
for _ in range(n):
    a.add_entry(input())

b=AuthLog()
n=int(input())
for _ in range(n):
    b.add_entry(input())

suma, top = analyze(a)
print("=== Firewall ===")
print("Blokowane pakiety:", suma)
print("Top IP:", ", ".join(f"{ip} ({ile})" for ip, ile in top))

suma, top = analyze(b)
print("=== Auth ===")
print("Nieudane logowania:", suma)
print("Top konto:", ", ".join(f"{user} ({ile})" for user, ile in top))