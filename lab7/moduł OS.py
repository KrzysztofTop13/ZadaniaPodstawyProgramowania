import os
katalog=input()
os.makedirs(f"{katalog}", exist_ok=True)

sciezka = os.path.join(f"{katalog}", "README.txt")
#print(sciezka)
with open(f"{sciezka}", "w", encoding='utf-8') as plik:
    print(f"Katalog projektu: {katalog}", file=plik)

print(f"Utworzono katalog: {katalog}")
if os.path.exists(sciezka):
    print ("Plik README.txt istnieje: True")
else:
    print ("Plik README.txt istnieje: False")
print(f"Zawartość katalogu: {os.listdir(str(katalog))}")

