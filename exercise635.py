def first_and_last(numbers):
    first = numbers[0]
    last = numbers[-1]
    return [first, last]


numbers = list(map(int, input("Введіть числа: ").split()))
result = first_and_last(numbers)
print(result)
