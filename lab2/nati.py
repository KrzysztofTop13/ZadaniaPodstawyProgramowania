saldo =0
while True:
    opcja=int(input())
    if opcja==0:
        print("Do widzenia")
        break
    elif opcja==1:
        kwota=int(input())
        print('Wplacono:',kwota)
        saldo+=kwota
    elif opcja == 2:
        kwota = int(input())
        if kwota>saldo:
            print("Brak srodkow")
        else:
            print('Wyplacono:', kwota)
            saldo-=kwota
    elif opcja==3:
        print("Saldo:", saldo)
    else:
        print("Nieznana opcja.")
