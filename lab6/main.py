import os, sys, datetime, random
#print(os.getcwd())
#print(os.listdir())
#try: os.mkdir('ąą')
#except WinError 183:
#    print("skibidi")
#print("skibidi", sys.argv[])
#print(sys.path())
#sys.exit()

#teraz=datetime.datetime.now()
#print(teraz.strftime("%d-%m-%Y %H:%M"))


## random
#random.randint(a,b)
#random.choice(lista)
#random.shuffle(lista) - dobrze robić kopie zapasowe list używając shuffle

# inne moduły math, statistics, json, re,
#jak posortować
lista=['1','2','3','4']
print(random.shuffle(lista,4))