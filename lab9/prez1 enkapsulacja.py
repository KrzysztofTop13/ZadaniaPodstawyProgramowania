class Samochod:
    def __init__ (self):
       self.__predkosc=0

    def przyspiesz (self, war):
        if war>=0:
            self.__predkosc+=war
        else:
            raise ValueError("Wartość o którą auto ma przyspieszyć musi być >=0")

    def zwolnij (self, war):
        if war>=0 and self.__predkosc-war>=0:
            self.__predkosc-=war
        else:
            raise ValueError("Auto nie może zwolnić do wartości ujemnej, oraz wartość o która ma zwolnić musi być >=0")
    @property   ## property daje mniej więcej tyle że nie musimy pisać potem adui.predkosc() tylko audi.predkosc
    def predkosc(self): #Getter
        return self.__predkosc

audi=Samochod()
print(audi.predkosc)
audi.przyspiesz(100)
print(audi.predkosc)



class VW(Samochod):
    def __init__ (self, stan):
        super().__init__()
        self.stan=stan
    def v (self,war):
        return(super().przyspiesz(war))

passat=VW("dobry")
passat.v(100)
print(passat.predkosc)
