
numbers = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

new_numbers = []

for t in numbers:
    new_t = t[:-1] + (100,)
    new_numbers.append(new_t)

print(new_numbers)
