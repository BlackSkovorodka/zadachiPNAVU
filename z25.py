def main():
    with open('him.txt') as file:
        s = file.read().strip()
    # Множество для хранения уникальных элементов
    elements = set()
    i = 0
    n = len(s)

    while i < n:
        # Проверяем следующий символ, если строчная буква, то это один элемент
        if i + 1 < n and 'a' <= s[i + 1] <= 'z':
            element = s[i:i + 2]
            i += 2
        else:
            element = s[i]
            i += 1

        elements.add(element)
    print(len(elements))

main()