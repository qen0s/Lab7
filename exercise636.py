def make_list(line):
    return [int(x) for x in line.split()]


def remove_duplicates(numbers):
    return list(set(numbers))


numbers = make_list(input("Введіть числа: "))
print(remove_duplicates(numbers))
