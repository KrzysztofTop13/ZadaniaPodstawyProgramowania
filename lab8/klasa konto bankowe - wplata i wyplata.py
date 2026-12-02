#Napisz klasę KontoBankowe z atrybutami: wlasciciel (string) i saldo (float, domyślnie 0).
#Metody:
#- wplata(kwota) — zwiększa saldo o kwotę i wypisuje 'Wpłacono: X. Saldo: Y'
#- wyplata(kwota) — jeśli kwota <= saldo, zmniejsza saldo i wypisuje 'Wypłacono: X. Saldo: Y'.
#  Jeśli brak środków, wypisuje 'Brak środków!'
#- __str__() — zwraca 'Konto(właściciel): saldo zł'
#
#Program pobierze: imię właściciela, kwotę wpłaty, kwotę wypłaty.
#Utworzy konto, wykona wpłatę, potem wypłatę, a na końcu wypisze konto.

class KontoBankowe:
    def __init__ (self, wlasciciel, saldo=0):
        self.wlasciciel=str(wlasciciel)
        self.saldo=float(saldo)
    def wplata(self, kwota):
        self.saldo+=kwota
        print(f"Wpłacono: {kwota}. Saldo: {self.saldo}.")
    def wyplata(self, kwota):
        if kwota>self.saldo:
            print("Brak środków!")
        else:
            self.saldo-=kwota
            print(f"Wypłacono {kwota}. Saldo {self.saldo}")
    def __str__ (self):
        return f"Konto({self.wlasciciel}: {self.saldo} zł)"
im=input()
wp=float(input())
wyp=float(input())
konto=KontoBankowe(im)
konto.wplata(wp)
konto.wyplata(wyp)
print(konto)