# converters.py
from config import LENGTH_UNITS, WEIGHT_UNITS

def convert_length(value, from_unit, to_unit):
    """
    Конвертация длины через метр.
    
    Аргументы:
        value: число для конвертации
        from_unit: исходная единица
        to_unit: целевая единица
    
    Возвращает:
        float: результат конвертации
    """
    value_in_meters = value * LENGTH_UNITS[from_unit]
    return value_in_meters / LENGTH_UNITS[to_unit]

def convert_weight(value, from_unit, to_unit):
    """
    Конвертация веса через килограмм.
    """
    value_in_kg = value * WEIGHT_UNITS[from_unit]
    return value_in_kg / WEIGHT_UNITS[to_unit]

def convert_temperature(value, from_unit, to_unit):
    """
    Конвертация температуры (нелинейная зависимость).
    Работаем через Цельсий как базовый.
    """
    # Сначала всё в Цельсий
    if from_unit == "Цельсий (°C)":
        celsius = value
    elif from_unit == "Фаренгейт (°F)":
        celsius = (value - 32) * 5/9
    else:  # Кельвин
        celsius = value - 273.15

    # Из Цельсия в целевую единицу
    if to_unit == "Цельсий (°C)":
        return celsius
    elif to_unit == "Фаренгейт (°F)":
        return (celsius * 9/5) + 32
    else:  # Кельвин
        return celsius + 273.15

def get_converter(category):
    """
    Фабрика: возвращает нужную функцию конвертации по категории.
    """
    converters = {
        "Длина": convert_length,
        "Масса": convert_weight,
        "Температура": convert_temperature
    }
    return converters.get(category)