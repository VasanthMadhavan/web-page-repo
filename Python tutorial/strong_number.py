def fact(n):
    if n in (0, 1):
        return 1

    return n * fact(n - 1)


number = input("Number: ")
total = 0
for i in number:
    total += fact(int(i))
    print(i)
print("Strong" if total == int(number) else "Not strong")
