import customtkinter as ctk

# --- Настройки темы ---
APP_SETTINGS = {
    "appearance_mode": "dark",  # Можно "light" или "dark"
    "color_theme": "green",      # Можно "blue", "dark-blue", "green"
    "window_size": "600x550",
    "window_title": "Конвертер величин P_S"
}

# --- Словари с единицами измерения ---
# Конвертация через базовую единицу (метр, килограмм)
LENGTH_UNITS = {
    "Метры (m)": 1.0,
    "Километры (km)": 1000.0,
    "Сантиметры (cm)": 0.01,
    "Миллиметры (mm)": 0.001,
    "Мили (mi)": 1609.344,
    "Дюймы (in)": 0.0254,
    "Футы (ft)": 0.3048
}

WEIGHT_UNITS = {
    "Килограммы (kg)": 1.0,
    "Граммы (g)": 0.001,
    "Тонны (t)": 1000.0,
    "Фунты (lb)": 0.453592,
    "Унции (oz)": 0.0283495
}

TEMPERATURE_UNITS = ["Цельсий (°C)", "Фаренгейт (°F)", "Кельвин (K)"]

# Категории и соответствующие им единицы
CATEGORIES = {
    "Длина": LENGTH_UNITS,
    "Масса": WEIGHT_UNITS,
    "Температура": TEMPERATURE_UNITS
}

# Цвета для интерфейса
COLORS = {
    "result_text": "#2ecc71",
    "detail_text": "gray",
    "error_bg": "#e74c3c"
}