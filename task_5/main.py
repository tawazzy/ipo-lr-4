# Запрашиваем ввод списка чисел
input_string = input("Введите числа через пробел: ")

# Преобразуем введенную строку в список чисел
# split() разделяет строку по пробелам, float() преобразует каждую часть в число
original_list = [float(x) for x in input_string.split()]

# Выводим исходный список 
print(f"Исходный список чисел: {original_list}")

# Создаем новый список
# Генератор списка
squares_list = [x**2 for x in original_list]

# Выводим результат с пояснениями
print(f"Список квадратов чисел: {squares_list}")

#  соответствие исходных чисел и их квадратов
print("\nСоответствие чисел и их квадратов:")
# zip для одновременного перебора двух списков
for original, squared in zip(original_list, squares_list):
    # пары число - квадрат
    print(f"{original} → {squared}")