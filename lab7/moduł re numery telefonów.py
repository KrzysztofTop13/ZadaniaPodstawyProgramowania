import re
tekst=input()
# co robią te r'  \d  [- ]?  itd.
numery=re.findall( r'\d{3}[- ]?\d{3}[- ]?\d{3}', tekst)
print(f"Znaleziono {len(numery)} numery/-ów.")
for n in numery:
    c = re.sub(r'\D', '', n)
    print(c[:3],"-",c[3:6],"-",c[6:], sep="")
