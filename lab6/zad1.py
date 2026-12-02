import os
name=input()
os.mkdir(name)
###with open("README.txt", "w") as plik:
#plik=open(f"{name}/README.txt", "w")
#print("Hello world!", file=plik)
#plik.close()

#sciezka=os.path.join(name, "Przeczytaj mnie.txt")
#plik=open(sciezka, "w")
#print("Witaj świecie!", file=plik)

with open(f"{name}/Readme.txt", "w") as plik:
    print("skibidi", file=plik)