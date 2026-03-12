import math


def format_result(value):
    """
    Красивое форматирование результата.

    Если число очень маленькое - в научном формате.
    Если целое - без дробной части.
    Иначе - с 4 знаками, но без лишних нулей.
    """
    if value == 0:
        return "0"

    # Для очень маленьких чисел
    if abs(value) < 0.0001 and value != 0:
        return f"{value:.6e}"

    # Для очень больших чисел
    if abs(value) > 1e6:
        return f"{value:.4e}"

    # Проверка на целое число с учетом погрешности
    if abs(value - round(value)) < 1e-10:
        return str(int(round(value)))

    # Убираем лишние нули в конце
    formatted = f"{value:.4f}".rstrip('0').rstrip('.')
    return formatted


def validate_number(input_str):
    """
    Проверяет, можно ли преобразовать строку в число.
    """
    if not input_str or input_str.strip() == "":
        return False

    # Разрешаем минус и точку
    if input_str in ["-", ".", "-."]:
        return False

    try:
        float(input_str)
        return True
    except ValueError:
        return False


def get_unit_list(category):
    """
    Возвращает список единиц для выбранной категории.
    """
    from config import CATEGORIES

    units_data = CATEGORIES.get(category, {})

    if isinstance(units_data, dict):
        return list(units_data.keys())
    return units_data  # для температуры это уже список


def quick_convert(value, from_unit, to_unit, category):
    """
    Быстрая конвертация без создания GUI (для тестов или доп. фич).
    """
    from converters import get_converter

    converter = get_converter(category)
    if converter:
        return converter(value, from_unit, to_unit)
    return None