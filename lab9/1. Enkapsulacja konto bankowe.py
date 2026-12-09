#Napisz klasę KontoBankowe z enkapsulacją (ukrywaniem danych):
#
#Atrybuty prywatne:
#- _wlasciciel (imię właściciela)
#- _saldo (saldo konta, domyślnie 0)
#
#Metody:
#- wplata(kwota) — zwiększa saldo (kwota musi być > 0, inaczej wypisz "Blad: kwota musi byc dodatnia")
#- wyplata(kwota) — zmniejsza saldo (kwota > 0 i <= saldo, inaczej odpowiedni błąd)
#- Właściwość saldo (@property) — zwraca aktualne saldo (getter bez settera)
#- __str__() — zwraca "Konto [wlasciciel]: [saldo:.2f] zl"
#Program: podaj imię, a potem polecenia: "wplata [kwota]", "wyplata [kwota]", "saldo", "koniec".


class KontoBankowe:
    def __init__ (self, wlasciciel):
        self._wlasciciel=wlasciciel
        self._saldo=0
    def wplata(self, kwota):
        if kwota >0:
            self._saldo+=kwota
            print(f"Wplata: {kwota:.2f} zl")
        else:
            print("Blad: kwota musi byc dodatnia")
    def wyplata(self, kwota):
        if 0<kwota<=self._saldo:
            self._saldo-=kwota
            print(f"Wyplata: {kwota:.2f} zl")
        else:
            print("Blad: kwota wyplaty musi byc dodatnia i nie większa od obecnego salda")
    @property
    def saldo(self):
        return f"Saldo: {self._saldo:.2f} zl"
    def __str__ (self):
        return f"Konto {self._wlasciciel}: {self._saldo:.2f} zl"
imie=input()
konto1=KontoBankowe(imie)
while True:
    inp=input()
    if inp=="koniec":
        break
    elif inp=="saldo":
        print(konto1.saldo)
    elif len(inp.split(" "))==2:
        akcja, kwota = inp.split(" ")
        kwota=int(kwota)
        if akcja=="wplata":
            konto1.wplata(kwota)
        if akcja=="wyplata":
            konto1.wyplata(kwota)
    else:
        print("Blad: nierozpoznana komenda")



