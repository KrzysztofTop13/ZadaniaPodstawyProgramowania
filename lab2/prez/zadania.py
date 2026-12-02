#1
#number=int(input("Podaj liczbę: "))
#if number>10:
#    print("Liczba jest wieksza od 10")

#2
#number=int(input("Podaj liczbe: "))
#if number%2==0:
#    print("Liczba jest parzysta")
#else:
#    print("Liczba jest nie parzysta")

#3
number=int(input("Podaj liczbe: "))
if 0<=number<=100:
    print("Liczba jest w zakresie")
else:
    print("Liczba jest poza zakresem")

#4
ocena=int(input("Podaj liczbę punktów (0-100): "))
if not 0<=ocena<=100:
    print("Niewłaściwa liczba punktów!")
    exit()
if ocena<50:
    print("niedostateczny")
elif ocena<70:
    print("dostateczny")
elif ocena<90:
    print("dobry")
elif ocena<=100:
    print("bardzo dobry")

#5
i=1
while i<=10:
    print(i)
    i+=1

#6
num=7
guess=int(input("Zgadnij liczbę od 1 do 10: "))
while(guess != num):
    guess=int(input("Zgadnij liczbę: "))
print("Zgadłeś!")

#7
print(*input("Podaj słowo: "), sep='\n')

#8
for i in range(1,11):
    if i==5:
        break
    print(i)

#9
for i in range(1,11):
    if i%2!=0:
        print(i)