from abc import ABC, abstractmethod
class RegulaDetekcji (ABC):
    @abstractmethod
    def analizuj(self, pakiet):
        pass
    @abstractmethod
    def pobierz_nazwe(self):
        pass
    @abstractmethod
    def loguj_wykrycie(self, pakiet):
        pass

class RegulaSQLInjection(RegulaDetekcji):
    #wykrywa wzorce SQL
    def __init__ (self):
        self.wzorce=["SELECT", "DROP", "UNION", "INSERT", "--", "' OR"]
    def analizuj

class RegulaXSS
    #wykrywa wzorce XSS