numbers=['12','2137',"skibidi"]
total=0
for num in numbers:
    try:
        total+=int(num)
    except ValueError:
        print("Skipped: " + num)
print(total)