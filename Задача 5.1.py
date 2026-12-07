numbers = [float(item) for item in input("Введіть числа через пробіл: ").split()]

if not numbers:
    print("Помилка: список порожній")
else:
    count = 0
    total = 0.0
    minimum = numbers[0]
    maximum = numbers[0]
    min_index = 0
    max_index = 0

    for index, value in enumerate(numbers):
        count += 1
        total += value
        if value < minimum:
            minimum = value
            min_index = index
        if value > maximum:
            maximum = value
            max_index = index

    print(f"Кількість елементів: {count}")
    print(f"Сума: {total:g}")
    print(f"Середнє: {total / count:g}")
    print(f"Мінімум: {minimum:g} (індекс {min_index})")
    print(f"Максимум: {maximum:g} (індекс {max_index})")