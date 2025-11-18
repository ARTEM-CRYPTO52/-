import random
import tkinter as tk


class RandomizerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Генератор случайных чисел")
        self.geometry("700x500")  # Размер окна

        # Метки и поля ввода для минимального и максимального значений
        tk.Label(self, text="Минимальное число:").pack()
        self.min_entry = tk.Entry(self)
        self.min_entry.pack()

        tk.Label(self, text="Максимальное число:").pack()
        self.max_entry = tk.Entry(self)
        self.max_entry.pack()

        # Поле для отображения случайного числа
        self.result_label = tk.Label(self, text="", font=("Arial", 100), fg="red")
        self.result_label.pack(pady=50)

        # Кнопка для генерации случайного числа
        tk.Button(self, text="Получить случайное число", command=self.generate_random_number).pack()

        # Привязываем нажатие клавиши ESC к событию генерации нового числа


    def generate_random_number(self):
        try:
            # Читаем введенные значения
            min_val = int(self.min_entry.get())
            max_val = int(self.max_entry.get())

            # Проверяем корректность введенных границ
            if min_val >= max_val or not isinstance(min_val, int) or not isinstance(max_val, int):
                raise ValueError("Ошибка: некорректный диапазон!")

            # Генерируем случайное число в заданном диапазоне
            result = random.randint(min_val, max_val)
            self.result_label.config(text=str(result))
        except Exception as ex:
            self.result_label.config(text=str(ex))


if __name__ == "__main__":
    app = RandomizerApp()
    app.mainloop()
