# Створіть генератор, який генерує послідовність Фібоначчі до певного числа N.

def fibonacci_generator(max_value):
    a, b = 0, 1
    while a <= max_value:
        yield a
        a, b = b, a + b


# Використання генератора для отримання чисел Фібоначчі
for num in fibonacci_generator(10):
    print(num)
