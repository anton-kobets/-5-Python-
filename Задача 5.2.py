def reverse_in_place(items):
    size = 0
    for _ in items:
        size += 1

    left = 0
    right = size - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1


numbers = input("Введіть елементи списку через пробіл: ").split()

print(f"До реверсу:    {numbers}")
reverse_in_place(numbers)
print(f"Після реверсу: {numbers}")