n=int(input("Enter a number:"))

for i in range(1,11):
    if n < 0:
        print("not valid")
    else:
        print(f"{n}**{i}={n*i}")

print("Here is the table of 5")
