# Напишіть ітератор, який повертає всі парні числа в діапазоні від 0 до N.

class Number:
    def __init__(self, max_value):
        self.max_value = max_value
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.max_value:
            result = self.current
            self.current += 2
            return result
        else:
            raise StopIteration


number = Number(10)

print(next(number))
print(next(number))
print(next(number))
print(next(number))
print(next(number))
print(next(number))
