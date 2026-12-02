#ile do końca roku
from datetime import datetime, date
data_tekst=input()
data1=datetime.strptime(data_tekst, "%d-%m-%Y").date()
rok=data1.year
data2=date(rok, 12, 31)
print((data2-data1).days)