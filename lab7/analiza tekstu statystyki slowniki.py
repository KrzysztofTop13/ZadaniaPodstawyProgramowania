tekst=""
while True:
    inp=input()
    if inp=="":
        break
    tekst+=inp
#ilosc zdań
ile_zdan=sum(1 for c in tekst if c in '.!?')

# ilosc słów
for znak in ".?!":
    tekst=tekst.replace(znak," ")
ile_slow=len(tekst.split())

#najczestsze słowo
slowa=tekst.split()
words={}
for slowo in slowa:
    if slowo in words:
        words[slowo]+=1
    else:
        words[slowo]=1
mostoften=max(words, key=len)
print(mostoften)
mostoftennum=max(words.values())

#najdluzsze slowo
najdl=max(slowa,key=len)

#średnia dl
suma=0
for slowo in slowa:
    suma+=len(slowo)
srednia=suma/ile_slow

print("Zdania: ", ile_zdan)
print("Slowa: ", ile_slow)
print("Najdluzsze slowo: ", najdl)
print("Najczestsze slowo: ", mostoften, "(",mostoftennum,")")
print("Srednia dlugosc slowa: ", srednia)