numbers = list(map(int, input("Введіть цілі числа через пробіл: ").split()))

even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)
