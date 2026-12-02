produkty=[]
produkty = []
def pobierz_produkty():
    global produkty
    while True:
        inp = input()
        if inp == "koniec":
            break
        else:
            try:
                nazwa, kategoria, cena = inp.split(", ")
                if nazwa.isalpha() and kategoria.isalpha():
                    try:
                        float(cena)
                        produkty.append((nazwa, kategoria, cena))
                    except ValueError:
                        print("Błędna cena:", cena)
                else:
                    print("Błędny format:", inp)
            except ValueError:
                print("Błędny format:", inp)
kategorie={}
def utworz_slownik_kategorii (produkty):
    global kategorie
    for element in produkty:
        nazwa, kategoria, cena = element
        if kategoria in kategorie:
            kategorie[kategoria].append(nazwa)
        else:
            kategorie[kategoria] = [nazwa]
    print(kategorie)
def wyswietl_kategorie (slownik, kategoria):
    def wyswietl_kategorie(slownik, kategoria):
        if kategoria in slownik:
            print(f"Produkty w kategorii {kategoria}: {', '.join(slownik[kategoria])}")
        else:
            print(f"Brak produktów w kategorii {kategoria}")

def main():
    pobierz_produkty()
    utworz_slownik_kategorii(produkty)
    wyswietl_kategorie(kategorie, k)
    print("Wczytano produktów", liczba)

if __name__ == '__main__':
    main()