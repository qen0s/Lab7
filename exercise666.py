def sort_by_length(text):
    words = sorted(text.split())
    words.sort(key=len)
    return ' '.join(words)


text = input("Введіть слова: ")
result = sort_by_length(text)
print(result)
