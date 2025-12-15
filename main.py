import os
from datetime import datetime


# ЗАДАЧА 1.Простой декоратор
def logger(old_function):
    """Декоратор для логирования в файл main.log"""

    def new_function(*args, **kwargs):
        call_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        func_name = old_function.__name__

        # Выполняем оригинальную функцию
        result = old_function(*args, **kwargs)

        # Логируем вызов и результат
        with open('main.log', 'a', encoding='utf-8') as f:
            f.write(f"{call_time} - функция: {func_name}\n")
            f.write(f"    аргументы: {args}, {kwargs}\n")
            f.write(f"    результат: {result}\n")
            f.write("-" * 50 + "\n")

        return result

    return new_function


# ЗАДАЧА 2.Параметризованный декоратор
def logger_path(path):
    """Декоратор с параметром пути к файлу"""

    def __logger(old_function):
        def new_function(*args, **kwargs):
            call_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            func_name = old_function.__name__

            # Выполняем оригинальную функцию
            result = old_function(*args, **kwargs)

            # Логируем вызов и результат
            with open(path, 'a', encoding='utf-8') as f:
                f.write(f"{call_time} - функция: {func_name}\n")
                f.write(f"    аргументы: {args}, {kwargs}\n")
                f.write(f"    результат: {result}\n")
                f.write("-" * 50 + "\n")

            return result

        return new_function

    return __logger


# Тесты
def test_1():
    """Тест для задачи 1"""
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path) as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'

    print("Тест 1 пройден!")


def test_2():
    """Тест для задачи 2"""
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger_path(path)
        def hello_world():
            return 'Hello World'

        @logger_path(path)
        def summator(a, b=0):
            return a + b

        @logger_path(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path) as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'

    print("Тест 2 пройден!")


# Запуск тестов
if __name__ == '__main__':
    print("Запуск тестов из лекции 3: Декораторы")
    print("=" * 50)

    test_1()
    test_2()

    print("=" * 50)
    print("Все тесты пройдены успешно!")
    print("\nСозданные файлы логов:")
    print("- main.log (задание 1)")
    print("- log_1.log, log_2.log, log_3.log (задание 2)")
