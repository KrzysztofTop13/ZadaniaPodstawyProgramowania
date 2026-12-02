import string
def szyfruj (tj,k):
    sz=""
    for char in tj:
        if char in string.punctuation or char == ' ' or char.isdecimal():
            sz+=char
            continue
        if char.isupper():
            base=65
        if char.islower():
            base=97
        pom=ord(char)-base+k
        pom%=26
        sz+=chr(pom+base)
    return sz
def deszyfruj (sz, k):
    tj=""
    for char in sz:
        if char in string.punctuation or char == ' ' or char.isdecimal():
            tj+=char
            continue
        if char.isupper():
            base=65
        if char.islower():
            base=97
        pom=ord(char)-base-k
        pom%=26
        tj+=chr(pom+base)
    return tj

op=input()
k=int(input())
t=input()

if op=="szyfruj":
    print(szyfruj(t,k))
if op=="deszyfruj":
    print(deszyfruj(t,k))
