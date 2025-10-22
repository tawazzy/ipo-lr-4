# Генератор списка: для каждого x в диапазоне 0-20, если x четное, возводим в квадрат
squares_list = [x**2 for x in range(21) if x % 2 == 0]

# выводим каждый элемент с пояснением
print("\n информация:")
for i, square in enumerate(squares_list):
    #корень квадратный
    number = int(square ** 0.5)
    print(f"Число {number} в квадрате = {square}")