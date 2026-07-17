# Створіть декоратор, який перехоплює та обробляє винятки, які виникають в ході виконання функції.

def exception_cather(fn):
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)

        except Exception as e:
            print(f'Функція {fn.__name__} впала з помилкою {e}')

    return wrapper


@exception_cather
def zero_division(a, b):
    result = a / b
    return result


zero_division(1, 0)
