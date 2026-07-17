# Напишіть генератор, який повертає послідовність парних чисел від 0 до N.

def new_value(max_value):
    a = 0
    while a <= max_value:
        yield a
        a += 2


for num in new_value(10):
    print(num)
