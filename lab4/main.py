lista = ['a', 'b', 'c']
krotka = tuple(lista)
print(krotka)
tekst = input()
wystapienia = {}
for litera in tekst:
    if litera in wystapienia:
        wystapienia[litera] += 1
    else:
        wystapienia[litera] = 1
print(wystapienia)