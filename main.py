import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip  # Для копирования в буфер обмена
import secrets  # Для криптографически безопасной генерации


class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор паролей")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        # Настройка стилей
        self.setup_styles()

        # Создание интерфейса
        self.create_widgets()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')

    def create_widgets(self):
        # Заголовок
        title_label = ttk.Label(
            self.root,
            text="Генератор безопасных паролей",
            font=('Arial', 16, 'bold')
        )
        title_label.pack(pady=20)

        # Фрейм для длины пароля
        length_frame = ttk.Frame(self.root)
        length_frame.pack(pady=10, padx=20, fill='x')

        ttk.Label(
            length_frame,
            text="Длина пароля:",
            font=('Arial', 11)
        ).pack(side='left', padx=(0, 10))

        # Поле ввода длины пароля
        self.length_var = tk.IntVar(value=12)
        self.length_spinbox = ttk.Spinbox(
            length_frame,
            from_=4,
            to=64,
            textvariable=self.length_var,
            width=10,
            font=('Arial', 11)
        )
        self.length_spinbox.pack(side='left')

        # Фрейм для выбора типов символов
        chars_frame = ttk.LabelFrame(
            self.root,
            text="Используемые символы",
            padding=15
        )
        chars_frame.pack(pady=15, padx=20, fill='x')

        # Флажки для выбора типов символов
        self.lower_var = tk.BooleanVar(value=True)
        self.upper_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)

        ttk.Checkbutton(
            chars_frame,
            text="Строчные буквы (a-z)",
            variable=self.lower_var
        ).pack(anchor='w', pady=3)

        ttk.Checkbutton(
            chars_frame,
            text="Заглавные буквы (A-Z)",
            variable=self.upper_var
        ).pack(anchor='w', pady=3)

        ttk.Checkbutton(
            chars_frame,
            text="Цифры (0-9)",
            variable=self.digits_var
        ).pack(anchor='w', pady=3)

        ttk.Checkbutton(
            chars_frame,
            text="Специальные символы (!@#$% и т.д.)",
            variable=self.symbols_var
        ).pack(anchor='w', pady=3)

        # Кнопка генерации
        generate_btn = ttk.Button(
            self.root,
            text="Сгенерировать пароль",
            command=self.generate_password,
            style='Accent.TButton'
        )
        generate_btn.pack(pady=20)

        # Поле для отображения пароля
        password_frame = ttk.Frame(self.root)
        password_frame.pack(pady=10, padx=20, fill='x')

        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(
            password_frame,
            textvariable=self.password_var,
            font=('Consolas', 12, 'bold'),
            state='readonly',
            justify='center'
        )
        self.password_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))

        # Кнопка копирования
        copy_btn = ttk.Button(
            password_frame,
            text="Копировать",
            command=self.copy_to_clipboard,
            width=10
        )
        copy_btn.pack(side='right')

        # Статус
        self.status_var = tk.StringVar()
        status_label = ttk.Label(
            self.root,
            textvariable=self.status_var,
            foreground='green'
        )
        status_label.pack(pady=10)

        # Создание стиля для акцентной кнопки
        self.style.configure('Accent.TButton', font=('Arial', 11, 'bold'))

        # Генерируем первый пароль
        self.generate_password()

    def generate_password(self):
        try:
            length = self.length_var.get()

            # Проверка минимальной длины
            if length < 4:
                messagebox.showwarning(
                    "Слишком короткий пароль",
                    "Длина пароля должна быть не менее 4 символов"
                )
                return

            # Сбор выбранных наборов символов
            char_sets = []

            if self.lower_var.get():
                char_sets.append(string.ascii_lowercase)
            if self.upper_var.get():
                char_sets.append(string.ascii_uppercase)
            if self.digits_var.get():
                char_sets.append(string.digits)
            if self.symbols_var.get():
                char_sets.append("!@#$%^&*()_+-=[]{}|;:,.<>?")

            # Проверка, что выбран хотя бы один набор символов
            if not char_sets:
                messagebox.showwarning(
                    "Не выбраны символы",
                    "Выберите хотя бы один тип символов для генерации пароля"
                )
                return

            # Создание объединенного набора символов
            all_chars = ''.join(char_sets)

            # Генерация пароля с гарантированным включением символов из каждого выбранного набора
            password_chars = []

            # Гарантируем хотя бы один символ из каждого выбранного набора
            if self.lower_var.get():
                password_chars.append(secrets.choice(string.ascii_lowercase))
            if self.upper_var.get():
                password_chars.append(secrets.choice(string.ascii_uppercase))
            if self.digits_var.get():
                password_chars.append(secrets.choice(string.digits))
            if self.symbols_var.get():
                password_chars.append(secrets.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))

            # Добираем остальные символы случайным образом
            remaining_length = length - len(password_chars)
            for _ in range(remaining_length):
                password_chars.append(secrets.choice(all_chars))

            # Перемешиваем символы для случайного порядка
            secrets.SystemRandom().shuffle(password_chars)

            # Собираем пароль
            password = ''.join(password_chars)

            # Обновляем поле с паролем
            self.password_var.set(password)

            # Обновляем статус
            self.status_var.set(f"Пароль длиной {length} символов сгенерирован")

            # Проверка надежности пароля
            self.check_password_strength(password)

        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число")

    def check_password_strength(self, password):
        """Проверка надежности пароля"""
        length = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(not c.isalnum() for c in password)

        score = 0
        if length >= 12:
            score += 2
        elif length >= 8:
            score += 1

        types_count = sum([has_lower, has_upper, has_digit, has_special])
        score += types_count - 1

        if score >= 4:
            self.password_entry.configure(foreground='dark green')
        elif score >= 2:
            self.password_entry.configure(foreground='orange')
        else:
            self.password_entry.configure(foreground='red')

    def copy_to_clipboard(self):
        password = self.password_var.get()
        if password:
            try:
                pyperclip.copy(password)
                self.status_var.set("Пароль скопирован в буфер обмена")
            except:
                # Если pyperclip не установлен, используем встроенный метод
                self.root.clipboard_clear()
                self.root.clipboard_append(password)
                self.root.update()
                self.status_var.set("Пароль скопирован в буфер обмена (через tkinter)")
        else:
            self.status_var.set("Сначала сгенерируйте пароль")


def main():
    root = tk.Tk()
    app = PasswordGeneratorApp(root)

    # Центрирование окна
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')

    root.mainloop()


if __name__ == "__main__":
    # Проверка зависимостей
    try:
        import pyperclip
    except ImportError:
        print("Библиотека pyperclip не установлена. Установите её:")
        print("pip install pyperclip")
        print("Или используйте встроенную функциональность копирования")

    main()
