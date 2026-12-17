#Napisz klasę Temperatura z:
#- Atrybutem instancji: stopnie (Celsjusza)
#- @staticmethod celsius_na_fahrenheit(c) — zwraca c * 9/5 + 32
#- @staticmethod fahrenheit_na_celsius(f) — zwraca (f - 32) * 5/9
#- @classmethod z_fahrenheit(cls, f) — tworzy obiekt Temperatura z °F (konwertując na °C)
#- __str__: '{stopnie:.1f}°C'
#
#Wyjaśnienie:
#- @staticmethod — metoda nie wymaga self ani cls. Działa jak zwykła funkcja w klasie.
#- @classmethod — metoda przyjmuje cls (klasę) zamiast self. Może tworzyć obiekty.
#- cls() jest jak Temperatura() — tworzy nowy obiekt klasy.
#
#Program pobierze temperaturę w °F, utworzy obiekt z_fahrenheit() i wypisze.
#
#Wejście: 212
#Wyjście:
#100.0°C
#212.0°F → 100.0°C

class Temperatura:
    def __init__ (self, stopnie):
        #stopnie = stopnie Celsjusza
        self.stopnie=stopnie
    @staticmethod
    def celsius_na_fahrenheit (c):
        return c*9/5+32
    @staticmethod
    def fahrenheit_na_celsius (f):
        return (f-32)*5/9
    @classmethod
    def z_fahrenheit(cls,f):
        return cls(Temperatura.fahrenheit_na_celsius(f))
    def __str__ (self):
        return f"{self.stopnie:.1f}°C"

f = float(input())
temp = Temperatura.z_fahrenheit(f)
print(temp)
print(f"{f:.1f}°F → {temp}")