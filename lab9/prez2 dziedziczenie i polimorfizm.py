class Publikacja:
    def __init__ (self, autor, tytul, rok):
        self._autor=autor
        self._tytul=tytul
        self._rok=rok
    def opis (self):
        return f"To jest opis publikacji: {self._autor}, {self._tytul}, {self._rok}"
class Ksiazka(Publikacja):
    def opis (self):
        return f"To jest opis książki: {self._autor}, {self._tytul}, {self._rok}"
class Ebook(Ksiazka):
    def __init__(self, autor, tytul, rok, format_pliku):
        super().__init__(autor, tytul, rok)
        self._format_pliku = format_pliku
    def opis (self):
        return f"To jest opis ebooka: {self._autor}, {self._tytul}, {self._rok}, {self._format_pliku}"

def wyswietl_opis(obiekt):
    print(obiekt.opis())

gazeta=Publikacja("Roman", "Tygodnik", 2027)
ksiazka=Ksiazka("Mark Twain", "Przygody Tomka Sawyera", 1876)
ebook=Ebook("Ktoś", "Coś", 2137, ".epub")

wyswietl_opis(ebook)









#klasy = {
#    "Publikacja": Publikacja,
#    "Ksiazka": Ksiazka,
#    "Ebook": Ebook,
#        }
#
#ob=input()
#wyswietl_opis(klasy[ob]())