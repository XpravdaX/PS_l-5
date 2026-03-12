import customtkinter as ctk
from gui import ConverterApp
from config import APP_SETTINGS


def main():
    """
    Главная функция запуска приложения.
    """
    ctk.set_appearance_mode(APP_SETTINGS["appearance_mode"])
    ctk.set_default_color_theme(APP_SETTINGS["color_theme"])

    root = ctk.CTk()
    app = ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()