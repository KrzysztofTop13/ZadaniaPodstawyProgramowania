import random
random.seed(42)
wylosowana=random.randint(1,100)
n=0
while True:
    guess=int(input())
    n+=1
    if guess==wylosowana:
        print(f"Brawo! Zgadłeś w {n} próbach!")
        break
    elif guess<wylosowana:
        print("Za mało!")
    elif guess>wylosowana:
        print("Za dużo!")

