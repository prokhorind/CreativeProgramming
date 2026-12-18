numbers = list(map(int, input("Введіть цілі числа через пробіл: ").split()))

for i in range(len(numbers)):
    sq = numbers[i] ** 2
    print(sq)
