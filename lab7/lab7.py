from datetime import datetime, date, timedelta
data1=input()
data2=input()
data1=datetime.strptime(data1, "%Y-%m-%d")
data2=datetime.strptime(data2, "%Y-%m-%d")
print(abs((data1-data2)).days)