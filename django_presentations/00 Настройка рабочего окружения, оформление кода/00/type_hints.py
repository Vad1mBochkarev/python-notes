# def <имя функции>(<аргумент>: <тип>) -> <возвращаемый тип>:

def is_rhomb(a_size: float, b_size: float) -> bool:
    """Принимает на вход длины сторон параллелограмма
       и проверяет, является ли параллелограмм ромбом."""
    # Вернёт True или False в зависимости от истинности выражения.
    return a_size == b_size


# Функция print_hi() ожидает строковый аргумент name,
# значение этого аргумента по умолчанию - 'незнакомец'.
# Функция ничего не возвращает, тип возвращаемых данных - None.
def print_hi(name: str = 'незнакомец') -> None:
    print('Привет,' + name + '!')


# Можно напечатать аннотации функций:
print(f'Аннотации для is_rhomb(): {is_rhomb.__annotations__}')

print(f'Аннотации для print_hi(): {print_hi.__annotations__}')






# Для применения модуля typing нужно импортировать или весь модуль,
# или необходимые типы из него.
from typing import Optional


def greet(name: Optional[str] = 'гость'):
    if name != 'гость':
    # Если в переменную name передана какая-то строка -
    # функция вернёт приветственную фразу:
        return f'Привет, {name}!'
    # Если же в переменную name ничего не передано 
    # и она приняла значение по умолчанию - функция вернёт Nоne.


# Функция greet() может вернуть строку или None,
# так что надо аннотировать переменную этими двумя типами.
result_no_name: Optional[str] = greet()
print(result_no_name)

result_has_name: Optional[str] = greet('Гвидо')
print(result_has_name) 







from typing import Union


# Функция будет успешно работать как с целыми числами,
# так и с десятичными дробями:
def is_rhomb(a_size: Union[int, float], b_size: Union[int, float]) -> bool:
    """Принимает на вход длины сторон параллелограмма
       и проверяет, является ли параллелограмм ромбом."""
    # Вернёт True или False в зависимости от истинности выражения.
    return a_size == b_size


def greet(name='гость'):
    if name != 'гость':
        return f'Привет, {name}!'


# Переменную, которая готова принять значения типа None и str,
# можно аннотировать и с помощью Union:
result_has_name: Union[str, None] = greet('Гвидо') 