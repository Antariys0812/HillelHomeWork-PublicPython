# Напишіть декоратор, який логує аргументи та результати викликаної функції.
import logging


def log_decorator(fn):
    logging.basicConfig(level=logging.INFO,
                        format='%(name)s - %(asctime)s: [%(levelname)s] - %(message)s')
    logger = logging.getLogger("log_event")

    def wrapper(*args, **kwargs):
        logger.info(f'Аргументи функції:{args}')
        result = fn(*args, **kwargs)
        logger.info(f'Результат функції:{result}')
        return result

    return wrapper


@log_decorator
def greetings(str):
    return str


greetings("hello")
