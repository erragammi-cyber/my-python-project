import tkinter as tk
from tkinter import ttk, messagebox
import calendar
from datetime import datetime
import threading
import time

class FitnessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Фитнес-приложение")
        self.root.geometry("800x700")
        self.root.configure(bg="#f0f0f0")
        
        # Стили
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Основные переменные
        self.selected_course = tk.StringVar()
        self.selected_days = set()
        self.current_month = datetime.now().month
        self.current_year = datetime.now().year
        
        # Словарь для хранения тренировок
        self.trainings = {}
        
        self.create_widgets()
        
    def create_widgets(self):
        # Основной фрейм
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок
        title_label = tk.Label(main_frame, text="Фитнес-приложение", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333")
        title_label.pack(pady=10)
        
        # Фрейм для выбора курса
        course_frame = tk.LabelFrame(main_frame, text="Выберите курс обучения", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333")
        course_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Кнопки для выбора курса
        course_buttons_frame = tk.Frame(course_frame, bg="#f0f0f0")
        course_buttons_frame.pack(pady=10)
        
        self.course_btn1 = tk.Button(course_buttons_frame, text="1", font=("Arial", 12), width=8, height=2, 
                                     command=lambda: self.select_course("1"), bg="#4CAF50", fg="white", relief="flat")
        self.course_btn1.pack(side=tk.LEFT, padx=5)
        
        self.course_btn2 = tk.Button(course_buttons_frame, text="2", font=("Arial", 12), width=8, height=2, 
                                     command=lambda: self.select_course("2"), bg="#2196F3", fg="white", relief="flat")
        self.course_btn2.pack(side=tk.LEFT, padx=5)
        
        self.course_btn3 = tk.Button(course_buttons_frame, text="3-5", font=("Arial", 12), width=8, height=2, 
                                     command=lambda: self.select_course("3-5"), bg="#FF9800", fg="white", relief="flat")
        self.course_btn3.pack(side=tk.LEFT, padx=5)
        
        # Скрыть кнопки до анимации (для демонстрации анимации появления)
        self.course_btn1.pack_forget()
        self.course_btn2.pack_forget()
        self.course_btn3.pack_forget()
        
        # Показать кнопки с анимацией
        self.root.after(500, self.animate_show_course_buttons)
        
        # Фрейм для параметров
        params_frame = tk.LabelFrame(main_frame, text="Введите Ваши параметры по основным нормативам", 
                                     font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333")
        params_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Кнопки для категорий параметров
        param_buttons_frame = tk.Frame(params_frame, bg="#f0f0f0")
        param_buttons_frame.pack(pady=10)
        
        self.strength_btn = tk.Button(param_buttons_frame, text="Сила", font=("Arial", 10), width=15, height=2, 
                                      command=self.show_strength_options, bg="#E91E63", fg="white", relief="flat")
        self.strength_btn.pack(side=tk.LEFT, padx=5)
        
        self.endurance_btn = tk.Button(param_buttons_frame, text="Выносливость", font=("Arial", 10), width=15, height=2, 
                                       command=self.show_endurance_options, bg="#9C27B0", fg="white", relief="flat")
        self.endurance_btn.pack(side=tk.LEFT, padx=5)
        
        self.speed_btn = tk.Button(param_buttons_frame, text="Быстрота", font=("Arial", 10), width=15, height=2, 
                                   command=self.show_speed_options, bg="#673AB7", fg="white", relief="flat")
        self.speed_btn.pack(side=tk.LEFT, padx=5)
        
        # Фреймы для параметров (изначально скрыты)
        self.strength_frame = tk.Frame(params_frame, bg="#f0f0f0")
        self.endurance_frame = tk.Frame(params_frame, bg="#f0f0f0")
        self.speed_frame = tk.Frame(params_frame, bg="#f0f0f0")
        
        # Параметры силы
        tk.Label(self.strength_frame, text="Подтягивания:", font=("Arial", 10), bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.pullups_entry = tk.Entry(self.strength_frame, font=("Arial", 10), width=10)
        self.pullups_entry.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(self.strength_frame, text="Подъем переворотом:", font=("Arial", 10), bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.flip_entry = tk.Entry(self.strength_frame, font=("Arial", 10), width=10)
        self.flip_entry.grid(row=1, column=1, padx=10, pady=5)
        
        # Параметры выносливости
        tk.Label(self.endurance_frame, text="Бег на 5 км:", font=("Arial", 10), bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.run5k_entry = tk.Entry(self.endurance_frame, font=("Arial", 10), width=10)
        self.run5k_entry.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(self.endurance_frame, text="Бег на 3 км:", font=("Arial", 10), bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.run3k_entry = tk.Entry(self.endurance_frame, font=("Arial", 10), width=10)
        self.run3k_entry.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(self.endurance_frame, text="Марш-бросок 5 км:", font=("Arial", 10), bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.march_entry = tk.Entry(self.endurance_frame, font=("Arial", 10), width=10)
        self.march_entry.grid(row=2, column=1, padx=10, pady=5)
        
        # Параметры быстроты
        tk.Label(self.speed_frame, text="Бег на 100 м:", font=("Arial", 10), bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.run100m_entry = tk.Entry(self.speed_frame, font=("Arial", 10), width=10)
        self.run100m_entry.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(self.speed_frame, text="Челночный бег 10x10:", font=("Arial", 10), bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.shuttle_entry = tk.Entry(self.speed_frame, font=("Arial", 10), width=10)
        self.shuttle_entry.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(self.speed_frame, text="Бег на 60 м:", font=("Arial", 10), bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.run60m_entry = tk.Entry(self.speed_frame, font=("Arial", 10), width=10)
        self.run60m_entry.grid(row=2, column=1, padx=10, pady=5)
        
        # Календарь
        calendar_frame = tk.LabelFrame(main_frame, text="Выберите дни тренировок", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333")
        calendar_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Управление календарем
        calendar_control_frame = tk.Frame(calendar_frame, bg="#f0f0f0")
        calendar_control_frame.pack(pady=10)
        
        self.prev_month_btn = tk.Button(calendar_control_frame, text="<", font=("Arial", 10), 
                                        command=self.prev_month, bg="#795548", fg="white", relief="flat")
        self.prev_month_btn.pack(side=tk.LEFT)
        
        self.month_label = tk.Label(calendar_control_frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333")
        self.month_label.pack(side=tk.LEFT, padx=20)
        
        self.next_month_btn = tk.Button(calendar_control_frame, text=">", font=("Arial", 10), 
                                        command=self.next_month, bg="#795548", fg="white", relief="flat")
        self.next_month_btn.pack(side=tk.LEFT)
        
        # Создание календаря
        self.calendar_frame = tk.Frame(calendar_frame, bg="white")
        self.calendar_frame.pack(pady=10)
        
        self.create_calendar()
        
        # Кнопка подтверждения выбора дней
        confirm_btn = tk.Button(main_frame, text="Подтвердить выбор дней", font=("Arial", 12), 
                                command=self.confirm_selected_days, bg="#4CAF50", fg="white", relief="flat")
        confirm_btn.pack(pady=10)
        
        # Инициализация скрытых фреймов
        self.hide_all_param_frames()
        
        # Добавить методы анимации
        self.animation_active = False
        
    def select_course(self, course):
        """Выбор курса обучения с анимацией"""
        self.selected_course.set(course)
        
        # Анимация нажатия
        btn_map = {"1": self.course_btn1, "2": self.course_btn2, "3-5": self.course_btn3}
        btn = btn_map[course]
        
        original_bg = btn.cget("bg")
        btn.config(bg="#FFEB3B", fg="#333")  # Желтый цвет при нажатии
        
        # Через 300мс вернуть цвет и скрыть кнопки с анимацией
        self.root.after(300, lambda: self.animate_hide_course_buttons())
        
        # Показать сообщение о выборе
        messagebox.showinfo("Курс выбран", f"Вы выбрали курс: {course}")
    
    def show_strength_options(self):
        """Показать параметры силы"""
        self.hide_all_param_frames()
        
        def animate():
            # Анимация появления
            self.strength_frame.pack_forget()  # Сначала скрываем
            self.root.update()
            time.sleep(0.1)
            self.strength_frame.pack(pady=10, fill=tk.X)
            self.root.update()
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()
        
        # Анимация нажатия
        original_bg = self.strength_btn.cget("bg")
        self.strength_btn.config(bg="#FFEB3B", fg="#333")
        self.root.after(300, lambda: self.strength_btn.config(bg=original_bg, fg="white"))
    
    def show_endurance_options(self):
        """Показать параметры выносливости"""
        self.hide_all_param_frames()
        
        def animate():
            # Анимация появления
            self.endurance_frame.pack_forget()  # Сначала скрываем
            self.root.update()
            time.sleep(0.1)
            self.endurance_frame.pack(pady=10, fill=tk.X)
            self.root.update()
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()
        
        # Анимация нажатия
        original_bg = self.endurance_btn.cget("bg")
        self.endurance_btn.config(bg="#FFEB3B", fg="#333")
        self.root.after(300, lambda: self.endurance_btn.config(bg=original_bg, fg="white"))
    
    def show_speed_options(self):
        """Показать параметры быстроты"""
        self.hide_all_param_frames()
        
        def animate():
            # Анимация появления
            self.speed_frame.pack_forget()  # Сначала скрываем
            self.root.update()
            time.sleep(0.1)
            self.speed_frame.pack(pady=10, fill=tk.X)
            self.root.update()
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()
        
        # Анимация нажатия
        original_bg = self.speed_btn.cget("bg")
        self.speed_btn.config(bg="#FFEB3B", fg="#333")
        self.root.after(300, lambda: self.speed_btn.config(bg=original_bg, fg="white"))
    
    def hide_all_param_frames(self):
        """Скрыть все фреймы параметров"""
        def animate():
            # Анимация исчезновения
            if self.strength_frame.winfo_viewable():
                self.strength_frame.pack_forget()
                self.root.update()
                time.sleep(0.1)
            
            if self.endurance_frame.winfo_viewable():
                self.endurance_frame.pack_forget()
                self.root.update()
                time.sleep(0.1)
            
            if self.speed_frame.winfo_viewable():
                self.speed_frame.pack_forget()
                self.root.update()
                time.sleep(0.1)
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()
    
    def create_calendar(self):
        """Создание календаря"""
        # Очистить предыдущий календарь
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
        
        # Заголовки дней недели
        days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
        for i, day in enumerate(days):
            label = tk.Label(self.calendar_frame, text=day, font=("Arial", 10, "bold"), 
                             bg="white", fg="#333", width=8, height=2)
            label.grid(row=0, column=i, padx=1, pady=1)
        
        # Получить календарь для текущего месяца
        cal = calendar.monthcalendar(self.current_year, self.current_month)
        
        # Обновить заголовок месяца
        month_name = calendar.month_name[self.current_month]
        self.month_label.config(text=f"{month_name} {self.current_year}")
        
        # Создать кнопки для дней
        for week_idx, week in enumerate(cal, start=1):
            for day_idx, day in enumerate(week):
                if day == 0:  # Пустая ячейка
                    label = tk.Label(self.calendar_frame, text="", bg="white", width=8, height=2)
                    label.grid(row=week_idx, column=day_idx, padx=1, pady=1)
                else:
                    # Проверить, является ли день сегодняшним
                    today = datetime.now()
                    is_today = (self.current_month == today.month and 
                                self.current_year == today.year and 
                                day == today.day)
                    
                    # Проверить, выбран ли день
                    date_key = f"{self.current_year}-{self.current_month:02d}-{day:02d}"
                    is_selected = date_key in self.selected_days
                    
                    if is_today and is_selected:
                        bg_color = "#FF5722"  # Оранжевый для сегодня и выбранного
                        fg_color = "white"
                    elif is_today:
                        bg_color = "#2196F3"  # Синий для сегодня
                        fg_color = "white"
                    elif is_selected:
                        bg_color = "#4CAF50"  # Зеленый для выбранного
                        fg_color = "white"
                    else:
                        bg_color = "white"
                        fg_color = "#333"
                    
                    btn = tk.Button(self.calendar_frame, text=str(day), font=("Arial", 9), 
                                    width=8, height=2, bg=bg_color, fg=fg_color,
                                    command=lambda d=day: self.select_day(d))
                    btn.grid(row=week_idx, column=day_idx, padx=1, pady=1)
    
    def select_day(self, day):
        """Выбор дня в календаре"""
        date_key = f"{self.current_year}-{self.current_month:02d}-{day:02d}"
        
        # Анимация нажатия
        btn = None
        for child in self.calendar_frame.winfo_children():
            if isinstance(child, tk.Button) and child.cget("text") == str(day):
                btn = child
                break
        
        if btn:
            # Временно изменить цвет для анимации
            original_bg = btn.cget("bg")
            original_fg = btn.cget("fg")
            
            # Если день уже выбран, убираем выбор
            if date_key in self.selected_days:
                self.selected_days.remove(date_key)
                # Вернуть цвет в зависимости от того, сегодня ли это
                today = datetime.now()
                is_today = (self.current_month == today.month and 
                            self.current_year == today.year and 
                            day == today.day)
                
                if is_today:
                    btn.config(bg="#2196F3", fg="white")
                else:
                    btn.config(bg="white", fg="#333")
            else:
                # Добавить день к выбору
                self.selected_days.add(date_key)
                btn.config(bg="#4CAF50", fg="white")
        
        # Показать тренировку для выбранного дня (пока пустое место)
        if date_key in self.trainings:
            training = self.trainings[date_key]
            messagebox.showinfo(f"Тренировка на {day}.{self.current_month}.{self.current_year}", 
                                f"Ваша тренировка:\n{training}")
        else:
            # Если тренировки еще нет, показываем сообщение
            messagebox.showinfo(f"Тренировка на {day}.{self.current_month}.{self.current_year}", 
                                "Тренировка на этот день еще не назначена.\nПожалуйста, дождитесь назначения тренировки.")
    
    def prev_month(self):
        """Переход к предыдущему месяцу"""
        self.current_month -= 1
        if self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.create_calendar()
    
    def next_month(self):
        """Переход к следующему месяцу"""
        self.current_month += 1
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        self.create_calendar()
    
    def confirm_selected_days(self):
        """Подтверждение выбора дней"""
        if not self.selected_days:
            messagebox.showwarning("Внимание", "Пожалуйста, выберите хотя бы один день для тренировки")
            return
        
        # Обновить календарь, чтобы подтвержденные дни остались помечены
        self.create_calendar()
        
        # Показать сообщение
        days_str = ", ".join([datetime.strptime(d, "%Y-%m-%d").strftime("%d.%m.%Y") for d in sorted(self.selected_days)])
        messagebox.showinfo("Выбор подтвержден", f"Выбранные дни:\n{days_str}\n\nТеперь вы можете нажать на дни в календаре, чтобы посмотреть тренировки.")
    
    def animate_show_course_buttons(self):
        """Анимация появления кнопок выбора курса"""
        if self.animation_active:
            return
            
        self.animation_active = True
        
        def animate():
            # Показать первую кнопку
            self.course_btn1.pack(side=tk.LEFT, padx=5)
            self.root.update()
            time.sleep(0.2)
            
            # Показать вторую кнопку
            self.course_btn2.pack(side=tk.LEFT, padx=5)
            self.root.update()
            time.sleep(0.2)
            
            # Показать третью кнопку
            self.course_btn3.pack(side=tk.LEFT, padx=5)
            self.root.update()
            
            self.animation_active = False
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()
    
    def animate_hide_course_buttons(self):
        """Анимация исчезновения кнопок выбора курса"""
        if self.animation_active:
            return
            
        self.animation_active = True
        
        def animate():
            # Скрыть все кнопки
            self.course_btn1.pack_forget()
            self.root.update()
            time.sleep(0.1)
            
            self.course_btn2.pack_forget()
            self.root.update()
            time.sleep(0.1)
            
            self.course_btn3.pack_forget()
            self.root.update()
            
            self.animation_active = False
        
        # Запускаем анимацию в отдельном потоке
        animation_thread = threading.Thread(target=animate)
        animation_thread.daemon = True
        animation_thread.start()


if __name__ == "__main__":
    root = tk.Tk()
    app = FitnessApp(root)
    root.mainloop()