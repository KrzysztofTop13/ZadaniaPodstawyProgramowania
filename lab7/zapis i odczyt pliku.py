r1=input()
r2=input()
r3=input()
with open("notatki.txt", "w") as plik:
    print(r1, file=plik)
    print(r2, file=plik)
    print(r3, file=plik)
with open("notatki.txt", "r") as plik1:
    wiersze=plik1.readlines()
lines=[]
for wiersz in wiersze:
    lines.append(wiersz.strip())
print("\n".join(lines))