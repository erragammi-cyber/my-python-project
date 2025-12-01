import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import calendar
from datetime import datetime
from tkcalendar import Calendar

class FitnessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Будь первым!")
        self.root.geometry("800x600")
        
        # Основные переменные
        self.course = tk.StringVar()
        self.selected_days = []
        self.trainings = {}
        
        # Создаем главные фреймы
        self.create_widgets()
        
    def create_widgets(self):
        # Создаем ноутбук для вкладок
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Вкладка выбора параметров
        self.setup_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.setup_frame, text="Настройки")
        
        # Вкладка предстоящих тренировок
        self.schedule_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.schedule_frame, text="Предстоящие тренировки")
        
        # Создаем фреймы с прокруткой
        self.create_scrollable_frames()
        
        # Настройка параметров
        self.setup_parameters()
        
        # Настройка календаря
        self.setup_calendar()
        
        # Настройка вкладки тренировок
        self.setup_schedule_tab()
        
    def create_scrollable_frames(self):
        # Создаем фреймы с прокруткой
        self.setup_canvas = tk.Canvas(self.setup_frame)
        self.setup_scrollbar = ttk.Scrollbar(self.setup_frame, orient="vertical", command=self.setup_canvas.yview)
        self.setup_scrollable_frame = ttk.Frame(self.setup_canvas)
        
        self.setup_scrollable_frame.bind(
            "<Configure>",
            lambda e: self.setup_canvas.configure(scrollregion=self.setup_canvas.bbox("all"))
        )
        
        self.setup_canvas.create_window((0, 0), window=self.setup_scrollable_frame, anchor="nw")
        self.setup_canvas.configure(yscrollcommand=self.setup_scrollbar.set)
        
        self.setup_canvas.pack(side="left", fill="both", expand=True)
        self.setup_scrollbar.pack(side="right", fill="y")
        
        # Привязываем колесико мыши к прокрутке
        self.setup_canvas.bind("<MouseWheel>", self._on_mousewheel)
        
        # Для вкладки тренировок
        self.schedule_canvas = tk.Canvas(self.schedule_frame)
        self.schedule_scrollbar = ttk.Scrollbar(self.schedule_frame, orient="vertical", command=self.schedule_canvas.yview)
        self.schedule_scrollable_frame = ttk.Frame(self.schedule_canvas)
        
        self.schedule_scrollable_frame.bind(
            "<Configure>",
            lambda e: self.schedule_canvas.configure(scrollregion=self.schedule_canvas.bbox("all"))
        )
        
        self.schedule_canvas.create_window((0, 0), window=self.schedule_scrollable_frame, anchor="nw")
        self.schedule_canvas.configure(yscrollcommand=self.schedule_scrollbar.set)
        
        self.schedule_canvas.pack(side="left", fill="both", expand=True)
        self.schedule_scrollbar.pack(side="right", fill="y")
        
        # Привязываем колесико мыши к прокрутке
        self.schedule_canvas.bind("<MouseWheel>", self._on_mousewheel)
        
    def _on_mousewheel(self, event):
        # Обработка прокрутки колесиком мыши
        canvas = event.widget
        if isinstance(canvas, tk.Canvas):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
    def setup_parameters(self):
        # Заголовок
        title_label = ttk.Label(self.setup_scrollable_frame, text="Будь первым!", font=("Arial", 16, "bold"))
        title_label.pack(pady=20)
        
        # Выбор курса
        course_frame = ttk.LabelFrame(self.setup_scrollable_frame, text="Выберите курс обучения", padding=10)
        course_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.course_var = tk.StringVar(value="1")
        courses = [("1", 1), ("2", 2), ("3-5", 3)]
        
        for text, value in courses:
            rb = ttk.Radiobutton(course_frame, text=text, variable=self.course_var, value=value)
            rb.pack(anchor=tk.W, pady=2)
        
        # Ввод параметров
        params_frame = ttk.LabelFrame(self.setup_scrollable_frame, text="Введите Ваши параметры по основным нормативам", padding=10)
        params_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Сила
        strength_frame = ttk.LabelFrame(params_frame, text="Сила", padding=10)
        strength_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(strength_frame, text="Подтягивания:").pack(anchor=tk.W)
        self.pullups_entry = ttk.Entry(strength_frame)
        self.pullups_entry.pack(fill=tk.X, pady=2)
        
        ttk.Label(strength_frame, text="Подъем переворотом:").pack(anchor=tk.W, pady=(10,0))
        self.chinups_entry = ttk.Entry(strength_frame)
        self.chinups_entry.pack(fill=tk.X, pady=2)
        
        # Выносливость
        endurance_frame = ttk.LabelFrame(params_frame, text="Выносливость", padding=10)
        endurance_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(endurance_frame, text="Бег на 5 километров (мин:сек):").pack(anchor=tk.W)
        self.run5k_entry = ttk.Entry(endurance_frame)
        self.run5k_entry.pack(fill=tk.X, pady=2)
        
        ttk.Label(endurance_frame, text="Бег на 3 километра (мин:сек):").pack(anchor=tk.W, pady=(10,0))
        self.run3k_entry = ttk.Entry(endurance_frame)
        self.run3k_entry.pack(fill=tk.X, pady=2)
        
        ttk.Label(endurance_frame, text="Марш-бросок на 5 километров (мин:сек):").pack(anchor=tk.W, pady=(10,0))
        self.march5k_entry = ttk.Entry(endurance_frame)
        self.march5k_entry.pack(fill=tk.X, pady=2)
        
        # Быстрота
        speed_frame = ttk.LabelFrame(params_frame, text="Быстрота", padding=10)
        speed_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(speed_frame, text="Бег на 100 метров (сек):").pack(anchor=tk.W)
        self.run100m_entry = ttk.Entry(speed_frame)
        self.run100m_entry.pack(fill=tk.X, pady=2)
        
        ttk.Label(speed_frame, text="Челночный бег 10 х 10 метров (сек):").pack(anchor=tk.W, pady=(10,0))
        self.shuttle10x10_entry = ttk.Entry(speed_frame)
        self.shuttle10x10_entry.pack(fill=tk.X, pady=2)
        
        ttk.Label(speed_frame, text="Бег на 60 метров (сек):").pack(anchor=tk.W, pady=(10,0))
        self.run60m_entry = ttk.Entry(speed_frame)
        self.run60m_entry.pack(fill=tk.X, pady=2)
        
    def setup_calendar(self):
        # Календарь
        calendar_frame = ttk.LabelFrame(self.setup_scrollable_frame, text="Выберите дни тренировок", padding=10)
        calendar_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Создаем календарь
        self.cal = Calendar(calendar_frame, selectmode='day', year=datetime.now().year, month=datetime.now().month)
        self.cal.pack(pady=10)
        
        # Кнопка подтверждения выбора
        confirm_button = ttk.Button(calendar_frame, text="Подтвердить выбор дней", command=self.confirm_days)
        confirm_button.pack(pady=10)
        
        # Метки для выбранных дней
        self.selected_days_label = ttk.Label(calendar_frame, text="Выбранные дни: Нет")
        self.selected_days_label.pack(pady=5)
        
        # Привязываем событие выбора даты
        self.cal.bind("<<CalendarSelected>>", self.on_date_select)
        
    def setup_schedule_tab(self):
        # Заголовок вкладки тренировок
        title_label = ttk.Label(self.schedule_scrollable_frame, text="Предстоящие тренировки", font=("Arial", 14, "bold"))
        title_label.pack(pady=20)
        
        # Инструкция
        instruction_label = ttk.Label(self.schedule_scrollable_frame, 
                                    text="Выберите дни тренировок во вкладке 'Настройки' для отображения тренировок")
        instruction_label.pack(pady=10)
        
        # Кнопка обновления
        refresh_button = ttk.Button(self.schedule_scrollable_frame, text="Обновить", command=self.refresh_schedule)
        refresh_button.pack(pady=10)
        
    def on_date_select(self, event):
        selected_date = self.cal.get_date()
        if selected_date not in self.selected_days:
            self.selected_days.append(selected_date)
        else:
            self.selected_days.remove(selected_date)
        
        self.update_selected_days_label()
        
    def confirm_days(self):
        # Подтверждение выбора дней
        self.update_selected_days_label()
        messagebox.showinfo("Подтверждение", f"Выбранные дни: {', '.join(self.selected_days)}")
        
    def update_selected_days_label(self):
        if self.selected_days:
            self.selected_days_label.config(text=f"Выбранные дни: {', '.join(self.selected_days)}")
        else:
            self.selected_days_label.config(text="Выбранные дни: Нет")
            
    def refresh_schedule(self):
        # Очищаем предыдущие элементы
        for widget in self.schedule_scrollable_frame.winfo_children():
            if widget.winfo_y() > 50:  # Сохраняем заголовок и кнопку
                widget.destroy()
        
        # Показываем тренировки для выбранных дней
        if self.selected_days:
            for day in self.selected_days:
                self.add_training_card(day)
        else:
            no_trainings_label = ttk.Label(self.schedule_scrollable_frame, 
                                         text="Нет выбранных дней тренировок. Перейдите во вкладку 'Настройки'.")
            no_trainings_label.pack(pady=20)
    
    def add_training_card(self, day):
        # Создаем карточку тренировки в стиле iOS
        card_frame = ttk.Frame(self.schedule_scrollable_frame, relief=tk.RAISED, borderwidth=2)
        card_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Заголовок с датой
        date_label = ttk.Label(card_frame, text=f"Тренировка на {day}", font=("Arial", 12, "bold"))
        date_label.pack(pady=5)
        
        # Проверяем, есть ли тренировка для этого дня
        if day in self.trainings:
            training_info = self.trainings[day]
            training_label = ttk.Label(card_frame, text=training_info, wraplength=400)
            training_label.pack(pady=5)
        else:
            no_training_label = ttk.Label(card_frame, text="Тренировка пока не назначена", 
                                        foreground="gray")
            no_training_label.pack(pady=5)
        
        # Кнопка для подробного просмотра
        details_button = ttk.Button(card_frame, text="Подробнее", 
                                  command=lambda d=day: self.show_training_details(d))
        details_button.pack(pady=5)
        
    def show_training_details(self, day):
        # Показываем подробности тренировки в новом окне
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Детали тренировки - {day}")
        details_window.geometry("500x400")
        
        # Заголовок
        title_label = ttk.Label(details_window, text=f"Тренировка на {day}", font=("Arial", 14, "bold"))
        title_label.pack(pady=20)
        
        # Проверяем, есть ли тренировка для этого дня
        if day in self.trainings:
            training_info = self.trainings[day]
            text_widget = tk.Text(details_window, wrap=tk.WORD, padx=20, pady=20)
            text_widget.insert(tk.END, training_info)
            text_widget.config(state=tk.DISABLED)
        else:
            text_widget = tk.Text(details_window, wrap=tk.WORD, padx=20, pady=20)
            text_widget.insert(tk.END, "Информация о тренировке пока не добавлена.")
            text_widget.config(state=tk.DISABLED)
        
        text_widget.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Кнопка закрытия
        close_button = ttk.Button(details_window, text="Закрыть", command=details_window.destroy)
        close_button.pack(pady=10)
        
    def get_user_data(self):
        # Собираем данные пользователя
        data = {
            'course': self.course_var.get(),
            'strength': {
                'pullups': self.pullups_entry.get(),
                'chinups': self.chinups_entry.get()
            },
            'endurance': {
                'run5k': self.run5k_entry.get(),
                'run3k': self.run3k_entry.get(),
                'march5k': self.march5k_entry.get()
            },
            'speed': {
                'run100m': self.run100m_entry.get(),
                'shuttle10x10': self.shuttle10x10_entry.get(),
                'run60m': self.run60m_entry.get()
            },
            'selected_days': self.selected_days
        }
        return data

def main():
    root = tk.Tk()
    app = FitnessApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()