# Реалізуйте ітератор для зворотного виведення елементів списку.

class Reverselst:
    def __init__(self, lst: list):
        self.lst = lst
        self.index = len(lst) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= 0:
            res = self.lst[self.index]
            self.index -= 1
            return res
        else:
            raise StopIteration


reverse_lst = Reverselst([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

for i in reverse_lst:
    print(i)
