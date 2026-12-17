def war (a):
    if a.isalnum():
        return True
    for char in a:
        if not char.isalnum():
            if char=="_":
                continue
            else:
                return False
    return True

class Uzytkownik:
    licznik_uzytkownikow=0
    dozwolone_role=["admin", "analyst", "viewer"]
    def __init__ (self, login, rola):
        self.login=login
        self.rola=rola
        Uzytkownik.licznik_uzytkownikow+=1

    @staticmethod
    def waliduj_login (login):
        if 3<=len(login)<=20 and war(login)==True:
            return True
        else:
            return False
    @classmethod
    def pobierz_statystyki(cls):
        return {"liczba_uzytkownikow": cls.licznik_uzytkownikow, "dozwolone role": cls.dozwolone_role}

    @classmethod
    def utworz_admina(cls, login):
        return cls(login, "admin")

    def __str__ (self):
        return f"Uzytkownik({self.login}, rola={self.rola})"

# Testowanie
print("Test walidacji loginu:")
print(f"'admin_1' - {Uzytkownik.waliduj_login('admin_1')}")
print(f"'ab' - {Uzytkownik.waliduj_login('ab')}")
print(f"'user@name' - {Uzytkownik.waliduj_login('user@name')}")

print("\nTworzenie użytkowników:")
u1 = Uzytkownik("jan_kowalski", "analyst")
u2 = Uzytkownik.utworz_admina("superadmin")
u3 = Uzytkownik("viewer_1", "viewer")

print(u1)
print(u2)
print(u3)

print("\nStatystyki:")
print(Uzytkownik.pobierz_statystyki())