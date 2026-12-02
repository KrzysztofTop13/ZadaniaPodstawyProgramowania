#wypisz rozmiary plików w folderze jako uniwersalna funkcja?
import os
for plik in os.listdir(sciezka=".")
    pelna_sciezka=os.path.join(sciezka, plik)
    if os.path.isfile(pelna_sciezka):
        rozmiar = os.path.getsize(pelna_sciezka)
        print(f"{plik}: {rozmiar} bajtów")