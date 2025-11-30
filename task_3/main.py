
while True:
    n = input("Введите количество строк: ")
    if n.isdigit() and int(n) > 0:
        n = int(n)
        break
    else:
        print("Ошибка")

text = ""
for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    text += line + " "

# Разбиваем на слова
words = text.split()

# Считаем уникальные слова
unique_words = set()
for word in words:
    unique_words.add(word)

# Выводим результат
print(f"Количество различных слов: {len(unique_words)}")