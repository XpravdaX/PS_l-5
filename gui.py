import customtkinter as ctk
from tkinter import messagebox
from config import APP_SETTINGS, COLORS, CATEGORIES
from converters import get_converter
from utils import format_result, get_unit_list, validate_number


class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_SETTINGS["window_title"])
        self.root.geometry(APP_SETTINGS["window_size"])
        self.root.resizable(False, False)

        # --- Переменные для хранения состояний ---
        self.category_var = ctk.StringVar(value="Длина")
        self.from_unit_var = ctk.StringVar()
        self.to_unit_var = ctk.StringVar()
        # Меняем DoubleVar на StringVar для большей гибкости
        self.input_value = ctk.StringVar(value="0")

        # Добавляем переменную для числового значения
        self.current_numeric_value = 0.0

        # Цвета для кнопки (будем менять при наведении)
        self.btn_default_color = "#2ecc71"  # зеленый
        self.btn_hover_color = "#27ae60"  # темно-зеленый

        # Создание интерфейса
        self._setup_ui()

        # Привязка событий
        self.category_var.trace('w', self._update_units)
        self._update_units()  # первичная инициализация

        # Привязка события на изменение поля ввода
        self.input_entry.bind('<KeyRelease>', self._on_input_change)

    def _setup_ui(self):
        """Приватный метод: создание всех элементов интерфейса."""

        # ----- Заголовок -----
        title_label = ctk.CTkLabel(
            self.root,
            text="Конвертер",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)

        # ----- Выбор категории -----
        self._create_category_section()

        # ----- Блок ввода -----
        self._create_input_section()

        # ----- Блок выбора единиц (с кнопкой свапа) -----
        self._create_units_section()

        # ----- Кнопка конвертации -----
        self._create_convert_button()

        # ----- Блок результата -----
        self._create_result_section()

    def _create_category_section(self):
        """Секция выбора категории."""
        category_frame = ctk.CTkFrame(self.root)
        category_frame.pack(pady=10, padx=20, fill="x")

        category_label = ctk.CTkLabel(
            category_frame,
            text="Категория:",
            font=ctk.CTkFont(size=14)
        )
        category_label.pack(side="left", padx=10)

        category_menu = ctk.CTkOptionMenu(
            category_frame,
            values=list(CATEGORIES.keys()),
            variable=self.category_var,
            width=200
        )
        category_menu.pack(side="right", padx=10)

    def _create_input_section(self):
        """Секция ввода числа."""
        input_frame = ctk.CTkFrame(self.root)
        input_frame.pack(pady=20, padx=20, fill="x")

        input_label = ctk.CTkLabel(
            input_frame,
            text="Введи число:",
            font=ctk.CTkFont(size=14)
        )
        input_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.input_entry = ctk.CTkEntry(
            input_frame,
            textvariable=self.input_value,
            width=200,
            placeholder_text="0.0"
        )
        self.input_entry.grid(row=0, column=1, padx=10, pady=10)

    def _create_units_section(self):
        """Секция выбора единиц измерения."""
        units_frame = ctk.CTkFrame(self.root)
        units_frame.pack(pady=10, padx=20, fill="x")

        # Настраиваем колонки для центрирования
        units_frame.grid_columnconfigure(0, weight=1)  # Левая метка
        units_frame.grid_columnconfigure(1, weight=1)  # Левое меню
        units_frame.grid_columnconfigure(2, weight=0)  # Кнопка свапа (фикс. ширина)
        units_frame.grid_columnconfigure(3, weight=1)  # Правое меню
        units_frame.grid_columnconfigure(4, weight=1)  # Правая метка

        # "Из"
        from_label = ctk.CTkLabel(
            units_frame,
            text="Из:",
            font=ctk.CTkFont(size=14)
        )
        from_label.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="e")

        self.from_menu = ctk.CTkOptionMenu(
            units_frame,
            variable=self.from_unit_var,
            width=180,
            dynamic_resizing=False
        )
        self.from_menu.grid(row=0, column=1, padx=(5, 5), pady=10, sticky="w")

        # Кнопка свапа (поменять местами) - теперь по центру!
        self.swap_btn = ctk.CTkButton(
            units_frame,
            text="⇅",
            width=50,
            height=40,
            command=self._swap_units,
            font=ctk.CTkFont(size=24, weight="bold"),
            fg_color="#3498db",  # синий
            hover_color="#2980b9",  # темно-синий при наведении
            corner_radius=8
        )
        self.swap_btn.grid(row=0, column=2, padx=5, pady=10, columnspan=1)

        # "В"
        self.to_menu = ctk.CTkOptionMenu(
            units_frame,
            variable=self.to_unit_var,
            width=180,
            dynamic_resizing=False
        )
        self.to_menu.grid(row=0, column=3, padx=(5, 5), pady=10, sticky="e")

        to_label = ctk.CTkLabel(
            units_frame,
            text="В:",
            font=ctk.CTkFont(size=14)
        )
        to_label.grid(row=0, column=4, padx=(5, 10), pady=10, sticky="w")

    def _create_convert_button(self):
        """Кнопка конвертации с эффектом наведения."""
        self.convert_btn = ctk.CTkButton(
            self.root,
            text="Конвертнуть",
            command=self.convert,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=self.btn_default_color,
            hover_color=self.btn_hover_color
        )
        self.convert_btn.pack(pady=20)

        # Добавляем эффекты наведения
        self.convert_btn.bind("<Enter>", self._on_enter)
        self.convert_btn.bind("<Leave>", self._on_leave)

    def _create_result_section(self):
        """Секция отображения результата."""
        result_frame = ctk.CTkFrame(self.root)
        result_frame.pack(pady=10, padx=20, fill="both", expand=True)

        result_label_title = ctk.CTkLabel(
            result_frame,
            text="Результат:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        result_label_title.pack(pady=(10, 5))

        self.result_label = ctk.CTkLabel(
            result_frame,
            text="0",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=COLORS["result_text"]
        )
        self.result_label.pack(pady=(5, 10))

        self.detail_label = ctk.CTkLabel(
            result_frame,
            text="",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["detail_text"],
            wraplength=500  # Перенос текста если длинный
        )
        self.detail_label.pack(pady=(0, 10))

    def _update_units(self, *args):
        """Обновление списка единиц при смене категории."""
        category = self.category_var.get()
        units = get_unit_list(category)

        # Обновляем меню
        self.from_menu.configure(values=units)
        self.to_menu.configure(values=units)

        # Устанавливаем значения по умолчанию
        if units:
            self.from_unit_var.set(units[0])
            self.to_unit_var.set(units[1] if len(units) > 1 else units[0])

    def _swap_units(self):
        """Меняет местами единицы измерения 'Из' и 'В'."""
        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()

        # Меняем местами
        self.from_unit_var.set(to_unit)
        self.to_unit_var.set(from_unit)

        # Если есть валидное введенное значение, сразу конвертируем
        if self.input_value.get().strip():
            self.convert()

    def _on_enter(self, event):
        """При наведении на кнопку."""
        self.convert_btn.configure(cursor="hand2")
        self.convert_btn.configure(text="Погнали!")

    def _on_leave(self, event):
        """Когда уводим мышь с кнопки."""
        self.convert_btn.configure(cursor="arrow")
        self.convert_btn.configure(text="Конвертнуть")

    def _on_input_change(self, event):
        """Обработка изменения поля ввода."""
        value = self.input_value.get().strip()
        if value == "" or value == "-" or value == ".":
            self.current_numeric_value = 0.0
        else:
            try:
                self.current_numeric_value = float(value)
            except ValueError:
                # Если ввели не число, оставляем предыдущее значение
                self.input_value.set(str(self.current_numeric_value))

    def _get_numeric_value(self):
        """Безопасное получение числового значения из поля ввода."""
        value_str = self.input_value.get().strip()

        if value_str == "":
            return 0.0

        try:
            return float(value_str)
        except ValueError:
            return self.current_numeric_value

    def convert(self):
        """Основная функция конвертации."""
        try:
            # Безопасно получаем числовое значение
            value = self._get_numeric_value()
            self.current_numeric_value = value

            # Обновляем поле ввода на всякий случай
            self.input_value.set(str(value))

            from_unit = self.from_unit_var.get()
            to_unit = self.to_unit_var.get()
            category = self.category_var.get()

            # Валидация
            if not from_unit or not to_unit:
                messagebox.showerror(
                    "Ошибка",
                    "Выбери единицы измерения, братан!"
                )
                return

            if from_unit == to_unit:
                # Если единицы одинаковые, просто показываем то же число
                result_str = format_result(value)
                self.result_label.configure(text=result_str)
                self.detail_label.configure(
                    text=f"{value} {from_unit} = {result_str} {to_unit} (ну ты чего, они же одинаковые)"
                )
                return

            # Получаем нужную функцию и конвертируем
            converter = get_converter(category)
            if converter is None:
                messagebox.showerror(
                    "Ошибка",
                    f"Конвертер для категории '{category}' не найден!"
                )
                return

            result = converter(value, from_unit, to_unit)

            # Форматируем и показываем результат
            result_str = format_result(result)

            self.result_label.configure(text=result_str)
            self.detail_label.configure(
                text=f"{value} {from_unit} = {result_str} {to_unit}"
            )

            # Анимация результата
            self._animate_result()

        except Exception as e:
            messagebox.showerror(
                "Ошибка",
                f"Что-то пошло не так: {e}"
            )

    def _animate_result(self):
        """Простая анимация результата (мигание)."""
        original_color = COLORS["result_text"]

        # Меняем цвет на белый и обратно
        self.result_label.configure(text_color="white")
        self.root.after(100, lambda: self.result_label.configure(text_color=original_color))