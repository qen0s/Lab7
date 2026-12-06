def print_reversed():
    n = int(input("Введіть число: "))
    if n != 0:
        print_reversed()
    print(n)


print_reversed()
