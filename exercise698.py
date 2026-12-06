def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)


a, b = map(int, input("Введіть a і b: ").split())
print(power(a, b))
