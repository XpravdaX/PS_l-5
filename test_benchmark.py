import time
from converters import convert_length, convert_weight, convert_temperature


def benchmark():
    """Замер всех типов конвертации (пакетный метод)"""

    test_cases = [
        ("Длина", convert_length, 100, "Метры (m)", "Километры (km)"),
        ("Масса", convert_weight, 5, "Килограммы (kg)", "Фунты (lb)"),
        ("Температура", convert_temperature, 0, "Цельсий (°C)", "Фаренгейт (°F)")
    ]

    print("Запускаем тест производительности...")
    print("=" * 50)

    for name, func, value, from_unit, to_unit in test_cases:
        # Прогрев (чтобы исключить накладные расходы)
        for _ in range(1000):
            func(value, from_unit, to_unit)

        # Основной замер - делаем 1 МИЛЛИОН операций!
        iterations = 1_000_000

        start = time.perf_counter()
        for _ in range(iterations):
            func(value, from_unit, to_unit)
        end = time.perf_counter()

        total_time = (end - start) * 1000  # в миллисекундах
        time_per_operation = total_time / iterations

        print(f"{name}:")
        print(f"  • {iterations:,} операций: {total_time:.2f} мс")
        print(f"  • 1 операция: {time_per_operation * 1000:.3f} мкс")  # микросекунды
        print(f"  • ≈ {time_per_operation * 1000 * 1000:.1f} нс")  # наносекунды
        print()

    print("=" * 60)
    print("Готово!")


if __name__ == "__main__":
    benchmark()