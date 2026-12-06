def sort_by_length_desc(text):
    words = sorted(text.split())
    words.sort(key=len, reverse=True)
    return ' '.join(words)


text = input("Введіть слова: ")
print(sort_by_length_desc(text))