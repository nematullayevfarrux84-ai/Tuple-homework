
a = int(input("a = "))
b = int(input("b = "))

sonlar = []

for i in range(a, b + 1):
    if i % 2 == 0:
        sonlar.append(i)

print("sonlar =", sonlar)
