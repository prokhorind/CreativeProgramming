numbers = list(map(float, input("Введіть числа через пробіл: ").split()))

min_val = numbers[0]
max_val = numbers[0]

for num in numbers[1:]:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num

print("Найменше:", min_val)
print("Найбільше:", max_val)
