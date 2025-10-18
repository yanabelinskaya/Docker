import tkinter as tk
from datetime import datetime, timezone, timedelta

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Цифровые Часы")
        self.root.geometry("400x150")
        self.root.configure(bg='black')
        self.root.resizable(False, False)
        
        # Создание виджетов
        self.create_widgets()
        
        # Запуск обновления времени
        self.update_time()
    
    def create_widgets(self):
        # Основная рамка
        main_frame = tk.Frame(self.root, bg='black')
        main_frame.pack(expand=True, fill='both')
        
        # Метка для времени
        self.time_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 36, "bold"),
            fg="#00FF41",  # Зеленый цвет в стиле "матрицы"
            bg="black"
        )
        self.time_label.pack(pady=20)
        
        # Метка для даты
        self.date_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 14),
            fg="#00AA31",
            bg="black"
        )
        self.date_label.pack()
    
    def update_time(self):
        # Создание московского часового пояса (UTC+3)
        moscow_tz = timezone(timedelta(hours=3))
        
        # Получение текущего времени в московском часовом поясе
        now = datetime.now(moscow_tz)
        
        # Форматирование времени
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%A, %d %B %Y")
        
        # Обновление меток
        self.time_label.config(text=current_time)
        self.date_label.config(text=current_date)
        
        # Планирование следующего обновления через 1000мс (1 секунда)
        self.root.after(1000, self.update_time)

def main():
    root = tk.Tk()
    app = DigitalClock(root)
    root.mainloop()

if __name__ == "__main__":
    main()
