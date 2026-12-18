
numbers = [[1, 2, 3], [4, 5, 6], [10, 11, 12], [7, 8, 9]]

max_list = numbers[0]

for lst in numbers:
    if sum(lst) > sum(max_list):
        max_list = lst

print(max_list)
