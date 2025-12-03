import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import datetime
import threading
import random
import json
import os

class AnimationManager:
    """Класс для управления анимациями в приложении"""
    
    def __init__(self, root):
        self.root = root
    
    def fade_in(self, widget, duration=500):
        """Плавное появление виджета"""
        # Временная реализация - просто показываем виджет
        widget.lift()
        widget.configure(state="normal")
    
    def fade_out(self, widget, duration=500):
        """Плавное исчезновение виджета"""
        # Временная реализация - просто скрываем виджет
        widget.lower()
        widget.configure(state="disabled")

class ThemeManager:
    """Класс для управления темами оформления"""
    
    def __init__(self):
        self.current_theme = "light"
        self.colors = {
            "light": {
                "bg": "#ffffff",
                "fg": "#000000",
                "accent": "#007AFF",
                "calendar_bg": "#f8f9fa",
                "calendar_fg": "#000000",
                "calendar_selected": "#007AFF",
                "calendar_today": "#e3f2fd",
                "button_bg": "#007AFF",
                "button_fg": "#ffffff",
                "card_bg": "#ffffff",
                "card_border": "#e0e0e0",
                "header_bg": "#f5f5f5",
                "completed_bg": "#34C759",
                "calendar_button_normal": "#f0f0f0",
                "calendar_button_selected": "#007AFF",
                "calendar_button_text": "#000000",
                "calendar_button_selected_text": "#ffffff"
            },
            "dark": {
                "bg": "#000000",
                "fg": "#ffffff",
                "accent": "#0A84FF",
                "calendar_bg": "#1c1c1e",
                "calendar_fg": "#ffffff",
                "calendar_selected": "#0A84FF",
                "calendar_today": "#2c2c2e",
                "button_bg": "#0A84FF",
                "button_fg": "#ffffff",
                "card_bg": "#1c1c1e",
                "card_border": "#444444",
                "header_bg": "#2c2c2e",
                "completed_bg": "#34C759",
                "calendar_button_normal": "#2c2c2e",
                "calendar_button_selected": "#0A84FF",
                "calendar_button_text": "#ffffff",
                "calendar_button_selected_text": "#ffffff"
            }
        }
    
    def get_theme(self):
        return self.colors[self.current_theme]
    
    def toggle_theme(self):
        if self.current_theme == "light":
            self.current_theme = "dark"
        else:
            self.current_theme = "light"
    
    def apply_theme_to_widget(self, widget):
        theme = self.get_theme()
        if isinstance(widget, tk.Tk):
            widget.configure(bg=theme["bg"])
        elif isinstance(widget, tk.Frame):
            widget.configure(bg=theme["bg"])
        elif isinstance(widget, tk.Label):
            widget.configure(bg=theme["bg"], fg=theme["fg"])
        elif isinstance(widget, tk.Button):
            widget.configure(bg=theme["button_bg"], fg=theme["button_fg"], 
                           activebackground=theme["accent"], activeforeground=theme["button_fg"])
        elif isinstance(widget, tk.Entry):
            widget.configure(bg=theme["calendar_bg"], fg=theme["fg"], 
                           insertbackground=theme["fg"], selectbackground=theme["accent"])
        elif isinstance(widget, tk.Text):
            widget.configure(bg=theme["calendar_bg"], fg=theme["fg"], 
                           insertbackground=theme["fg"], selectbackground=theme["accent"])
        elif isinstance(widget, tk.Canvas):
            widget.configure(bg=theme["bg"], highlightbackground=theme["bg"])
        elif isinstance(widget, ttk.Treeview):
            style = ttk.Style()
            style.configure("Treeview", 
                           background=theme["calendar_bg"],
                           foreground=theme["fg"],
                           fieldbackground=theme["calendar_bg"])
            style.map("Treeview", background=[('selected', theme["accent"])])
        elif isinstance(widget, ttk.Notebook):
            style = ttk.Style()
            style.configure("TNotebook", background=theme["bg"])
            style.configure("TNotebook.Tab", background=theme["header_bg"], foreground=theme["fg"])
            style.map("TNotebook.Tab", background=[("selected", theme["accent"])], 
                     foreground=[("selected", theme["button_fg"])])

class CalendarFrame(ttk.Frame):
    """Компонент календаря в стиле iOS"""
    
    def __init__(self, parent, app, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.theme_manager = app.theme_manager
        self.animation_manager = app.animation_manager
        
        self.current_month = datetime.date.today().month
        self.current_year = datetime.date.today().year
        self.selected_days = set()
        
        self.create_widgets()
        self.update_calendar()
    
    def create_widgets(self):
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.prev_button = ttk.Button(header_frame, text="◀", command=self.prev_month)
        self.prev_button.pack(side=tk.LEFT)
        
        self.month_label = ttk.Label(header_frame, text="", font=("Arial", 16, "bold"))
        self.month_label.pack(side=tk.LEFT, expand=True)
        
        self.next_button = ttk.Button(header_frame, text="▶", command=self.next_month)
        self.next_button.pack(side=tk.RIGHT)
        
        days_header_frame = ttk.Frame(self)
        days_header_frame.pack(fill=tk.X, padx=10, pady=(0, 5))
        
        days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
        for i, day in enumerate(days):
            label = ttk.Label(days_header_frame, text=day, font=("Arial", 10, "bold"))
            label.grid(row=0, column=i, sticky="ew", padx=2)
            days_header_frame.grid_columnconfigure(i, weight=1)
        
        self.calendar_grid = ttk.Frame(self)
        self.calendar_grid.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.confirm_button = ttk.Button(self, text="Подтвердить выбор", command=self.confirm_selection)
        self.confirm_button.pack(pady=10)
        
        self.bind_mousewheel()
    
    def bind_mousewheel(self):
        """Привязка прокрутки колесиком мыши"""
        def on_mousewheel(event):
            self.master.master.master.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.bind("<MouseWheel>", on_mousewheel)
        self.bind("<Button-4>", lambda e: self.master.master.master.yview_scroll(-1, "units"))
        self.bind("<Button-5>", lambda e: self.master.master.master.yview_scroll(1, "units"))
    
    def update_calendar(self):
        for widget in self.calendar_grid.winfo_children():
            widget.destroy()
        
        month_names = [
            "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
            "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
        ]
        self.month_label.config(text=f"{month_names[self.current_month-1]} {self.current_year}")
        
        first_day = datetime.date(self.current_year, self.current_month, 1)
        last_day = datetime.date(self.current_year, self.current_month, 
                                datetime.monthrange(self.current_year, self.current_month)[1])
        
        start_weekday = first_day.weekday()
        
        day = 1
        for week in range(6):
            for weekday in range(7):
                if week == 0 and weekday < start_weekday:
                    label = tk.Label(
                        self.calendar_grid,
                        text="",
                        width=4,
                        height=2,
                        relief="flat",
                        font=("Arial", 12)
                    )
                    label.grid(row=week, column=weekday, padx=1, pady=1)
                elif day <= last_day.day:
                    date = datetime.date(self.current_year, self.current_month, day)
                    
                    today = datetime.date.today()
                    is_today = (date == today)
                    
                    is_selected = date in self.selected_days
                    
                    theme = self.theme_manager.get_theme()
                    
                    btn = tk.Button(
                        self.calendar_grid,
                        text=str(day),
                        width=4,
                        height=2,
                        relief="flat",
                        font=("Arial", 12, "bold" if is_today else "normal"),
                        command=lambda d=date: self.select_day(d),
                        bg=theme["calendar_button_selected"] if is_selected 
                           else theme["calendar_button_normal"] if is_today 
                           else theme["calendar_bg"],
                        fg=theme["calendar_button_selected_text"] if is_selected 
                           else theme["accent"] if is_today 
                           else theme["calendar_button_text"],
                        activebackground=theme["accent"],
                        activeforeground=theme["button_fg"]
                    )
                    
                    training = self.app.get_training_for_date(date)
                    if training and training != "Тренировка пока не назначена":
                        btn.configure(text=f"{day}\nТренировка", font=("Arial", 10))
                    
                    btn.grid(row=week, column=weekday, padx=1, pady=1)
                    day += 1
                    
                    if day > last_day.day:
                        break
            if day > last_day.day:
                break
    
    def select_day(self, date):
        if date in self.selected_days:
            self.selected_days.remove(date)
        else:
            self.selected_days.add(date)
        
        self.update_calendar()
        self.app.trainings_frame.update_trainings()
    
    def prev_month(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.update_calendar()
    
    def next_month(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.update_calendar()
    
    def confirm_selection(self):
        if not self.selected_days:
            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите хотя бы один день")
            return
        
        self.app.generate_trainings_for_selected_days()
        self.update_calendar()
        self.app.trainings_frame.update_trainings()

class TrainingCard(ttk.Frame):
    """Карточка тренировки в стиле iOS"""
    
    def __init__(self, parent, date, training, app, **kwargs):
        super().__init__(parent, **kwargs)
        self.date = date
        self.training = training
        self.app = app
        self.theme_manager = app.theme_manager
        self.is_completed = False
        
        self.create_widgets()
        self.apply_theme()
    
    def create_widgets(self):
        self.main_frame = tk.Frame(self, relief="flat", bd=1)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.date_label = tk.Label(
            self.main_frame,
            text=self.date.strftime("%d %B %Y"),
            font=("Arial", 14, "bold"),
            anchor="w"
        )
        self.date_label.pack(fill=tk.X, padx=10, pady=(10, 5))
        
        self.description_label = tk.Label(
            self.main_frame,
            text=self.training,
            font=("Arial", 12),
            anchor="w",
            justify=tk.LEFT
        )
        self.description_label.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        button_frame = tk.Frame(self.main_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.completed_button = tk.Button(
            button_frame,
            text="Выполнено",
            command=self.mark_completed,
            font=("Arial", 12),
            bg="#34C759",
            fg="white",
            relief="flat",
            padx=10,
            pady=5
        )
        self.completed_button.pack(side=tk.RIGHT)
        
        self.details_button = tk.Button(
            button_frame,
            text="Подробнее",
            command=self.show_details,
            font=("Arial", 12),
            bg="#007AFF",
            fg="white",
            relief="flat",
            padx=10,
            pady=5
        )
        self.details_button.pack(side=tk.RIGHT, padx=(0, 10))
        
        # Привязываем клики на всю карточку
        self.bind("<Button-1>", self.show_details)
        self.date_label.bind("<Button-1>", self.show_details)
        self.description_label.bind("<Button-1>", self.show_details)
        self.main_frame.bind("<Button-1>", self.show_details)
        
        # Привязываем событие движения мыши для подсветки
        self.main_frame.bind("<Enter>", self.on_enter)
        self.main_frame.bind("<Leave>", self.on_leave)
    
    def on_enter(self, event):
        theme = self.theme_manager.get_theme()
        self.main_frame.configure(bg=theme["header_bg"])
    
    def on_leave(self, event):
        theme = self.theme_manager.get_theme()
        self.main_frame.configure(bg=theme["card_bg"])
    
    def apply_theme(self):
        theme = self.theme_manager.get_theme()
        self.configure(bg=theme["bg"])
        self.main_frame.configure(bg=theme["card_bg"], 
                                highlightbackground=theme["card_border"], 
                                highlightthickness=1)
        self.date_label.configure(bg=theme["card_bg"], fg=theme["fg"])
        self.description_label.configure(bg=theme["card_bg"], fg=theme["fg"])
    
    def mark_completed(self):
        self.is_completed = True
        self.main_frame.configure(highlightbackground="#34C759", highlightthickness=2)
        self.completed_button.configure(bg="#34C759", text="Выполнено ✓")
        
        messages = [
            "Ты молодец, так держать!",
            "Отличная работа! Продолжай в том же духе!",
            "Ты на правильном пути к цели!",
            "Молодец! Каждый шаг приближает к победе!",
            "Упорство и труд - залог успеха!"
        ]
        message = random.choice(messages)
        messagebox.showinfo("Мотивация", message)
    
    def show_details(self, event=None):
        details_window = tk.Toplevel(self)
        details_window.title(f"Тренировка на {self.date.strftime('%d %B %Y')}")
        details_window.geometry("500x400")
        
        theme = self.theme_manager.get_theme()
        details_window.configure(bg=theme["bg"])
        
        text_widget = tk.Text(
            details_window,
            wrap=tk.WORD,
            bg=theme["calendar_bg"],
            fg=theme["fg"],
            insertbackground=theme["fg"],
            selectbackground=theme["accent"]
        )
        text_widget.insert(tk.END, self.training)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        close_button = tk.Button(
            details_window,
            text="Закрыть",
            command=details_window.destroy,
            bg=theme["button_bg"],
            fg=theme["button_fg"],
            activebackground=theme["accent"],
            activeforeground=theme["button_fg"]
        )
        close_button.pack(pady=10)

class TrainingsFrame(ttk.Frame):
    """Вкладка с предстоящими тренировками"""
    
    def __init__(self, parent, app, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.theme_manager = app.theme_manager
        self.trainings = {}
        
        self.create_widgets()
        self.bind_mousewheel()
    
    def create_widgets(self):
        header = ttk.Label(self, text="Предстоящие тренировки", font=("Arial", 16, "bold"))
        header.pack(pady=10)
        
        self.canvas = tk.Canvas(self, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def bind_mousewheel(self):
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def _bind_to_mousewheel(event):
            self.canvas.bind_all("<MouseWheel>", _on_mousewheel)
            self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
            self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))
        
        def _unbind_from_mousewheel(event):
            self.canvas.unbind_all("<MouseWheel>")
            self.canvas.unbind_all("<Button-4>")
            self.canvas.unbind_all("<Button-5>")
        
        self.canvas.bind('<Enter>', _bind_to_mousewheel)
        self.canvas.bind('<Leave>', _unbind_from_mousewheel)
    
    def update_trainings(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Сортируем тренировки по дате
        sorted_trainings = sorted(self.app.trainings.items(), key=lambda x: x[0])
        
        for date, training in sorted_trainings:
            card = TrainingCard(self.scrollable_frame, date, training, self.app)
            card.pack(fill=tk.X, padx=5, pady=2)
    
    def add_training(self, date, training):
        self.trainings[date] = training
        self.update_trainings()

class ParameterInputFrame(ttk.Frame):
    """Компонент ввода параметров"""
    
    def __init__(self, parent, app, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.parameters = {}
        
        self.create_widgets()
    
    def create_widgets(self):
        header = ttk.Label(self, text="Введите Ваши параметры по основным нормативам", 
                          font=("Arial", 14, "bold"))
        header.pack(pady=10)
        
        notebook = ttk.Notebook(self)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_strength_frame(notebook)
        self.create_endurance_frame(notebook)
        self.create_speed_frame(notebook)
    
    def create_strength_frame(self, parent):
        frame = ttk.Frame(parent)
        parent.add(frame, text="Сила")
        
        ttk.Label(frame, text="Подтягивания").pack(pady=5)
        self.pullups_entry = ttk.Entry(frame)
        self.pullups_entry.pack(pady=5)
        
        ttk.Label(frame, text="Подъем переворотом").pack(pady=5)
        self.chinups_entry = ttk.Entry(frame)
        self.chinups_entry.pack(pady=5)
        
        ttk.Label(frame, text="Отжимания").pack(pady=5)
        self.pushups_entry = ttk.Entry(frame)
        self.pushups_entry.pack(pady=5)
    
    def create_endurance_frame(self, parent):
        frame = ttk.Frame(parent)
        parent.add(frame, text="Выносливость")
        
        ttk.Label(frame, text="Бег на 5 км (мин:сек)").pack(pady=5)
        self.run5k_entry = ttk.Entry(frame)
        self.run5k_entry.pack(pady=5)
        
        ttk.Label(frame, text="Бег на 3 км (мин:сек)").pack(pady=5)
        self.run3k_entry = ttk.Entry(frame)
        self.run3k_entry.pack(pady=5)
        
        ttk.Label(frame, text="Марш-бросок на 5 км (мин:сек)").pack(pady=5)
        self.march5k_entry = ttk.Entry(frame)
        self.march5k_entry.pack(pady=5)
    
    def create_speed_frame(self, parent):
        frame = ttk.Frame(parent)
        parent.add(frame, text="Быстрота")
        
        ttk.Label(frame, text="Бег на 100 м (сек)").pack(pady=5)
        self.run100m_entry = ttk.Entry(frame)
        self.run100m_entry.pack(pady=5)
        
        ttk.Label(frame, text="Челночный бег 10x10 (сек)").pack(pady=5)
        self.shuttle10x10_entry = ttk.Entry(frame)
        self.shuttle10x10_entry.pack(pady=5)
        
        ttk.Label(frame, text="Бег на 60 м (сек)").pack(pady=5)
        self.run60m_entry = ttk.Entry(frame)
        self.run60m_entry.pack(pady=5)
    
    def get_parameters(self):
        params = {}
        
        if self.pullups_entry.get():
            try:
                params['pullups'] = int(self.pullups_entry.get())
            except ValueError:
                pass
        
        if self.chinups_entry.get():
            try:
                params['chinups'] = int(self.chinups_entry.get())
            except ValueError:
                pass
                
        if self.pushups_entry.get():
            try:
                params['pushups'] = int(self.pushups_entry.get())
            except ValueError:
                pass
        
        if self.run5k_entry.get():
            try:
                time_parts = self.run5k_entry.get().split(':')
                if len(time_parts) == 2:
                    params['run5k'] = int(time_parts[0]) * 60 + int(time_parts[1])
            except ValueError:
                pass
        
        if self.run3k_entry.get():
            try:
                time_parts = self.run3k_entry.get().split(':')
                if len(time_parts) == 2:
                    params['run3k'] = int(time_parts[0]) * 60 + int(time_parts[1])
            except ValueError:
                pass
        
        if self.march5k_entry.get():
            try:
                time_parts = self.march5k_entry.get().split(':')
                if len(time_parts) == 2:
                    params['march5k'] = int(time_parts[0]) * 60 + int(time_parts[1])
            except ValueError:
                pass
        
        if self.run100m_entry.get():
            try:
                params['run100m'] = float(self.run100m_entry.get())
            except ValueError:
                pass
        
        if self.shuttle10x10_entry.get():
            try:
                params['shuttle10x10'] = float(self.shuttle10x10_entry.get())
            except ValueError:
                pass
        
        if self.run60m_entry.get():
            try:
                params['run60m'] = float(self.run60m_entry.get())
            except ValueError:
                pass
        
        return params

class TrainingGenerator:
    """Генератор тренировок на основе введенных данных"""
    
    def __init__(self):
        self.standards = {
            1: {
                "pullups": {"excellent": 15, "good": 12, "satisfactory": 8},
                "chinups": {"excellent": 8, "good": 6, "satisfactory": 4},
                "pushups": {"excellent": 50, "good": 40, "satisfactory": 25},
                "run100m": {"excellent": 13.0, "good": 14.0, "satisfactory": 16.0},
                "run60m": {"excellent": 8.0, "good": 9.0, "satisfactory": 11.0},
                "shuttle10x10": {"excellent": 10.0, "good": 11.0, "satisfactory": 13.0},
                "run3k": {"excellent": 12*60, "good": 13*60, "satisfactory": 15*60},
                "run5k": {"excellent": 20*60, "good": 22*60, "satisfactory": 25*60},
                "march5k": {"excellent": 40*60, "good": 45*60, "satisfactory": 50*60}
            },
            2: {
                "pullups": {"excellent": 13, "good": 10, "satisfactory": 6},
                "chinups": {"excellent": 7, "good": 5, "satisfactory": 3},
                "pushups": {"excellent": 45, "good": 35, "satisfactory": 20},
                "run100m": {"excellent": 13.5, "good": 14.5, "satisfactory": 16.5},
                "run60m": {"excellent": 8.5, "good": 9.5, "satisfactory": 11.5},
                "shuttle10x10": {"excellent": 10.5, "good": 11.5, "satisfactory": 13.5},
                "run3k": {"excellent": 12.5*60, "good": 13.5*60, "satisfactory": 15.5*60},
                "run5k": {"excellent": 21*60, "good": 23*60, "satisfactory": 26*60},
                "march5k": {"excellent": 42*60, "good": 47*60, "satisfactory": 52*60}
            },
            3: {
                "pullups": {"excellent": 12, "good": 9, "satisfactory": 5},
                "chinups": {"excellent": 6, "good": 4, "satisfactory": 2},
                "pushups": {"excellent": 40, "good": 30, "satisfactory": 15},
                "run100m": {"excellent": 14.0, "good": 15.0, "satisfactory": 17.0},
                "run60m": {"excellent": 9.0, "good": 10.0, "satisfactory": 12.0},
                "shuttle10x10": {"excellent": 11.0, "good": 12.0, "satisfactory": 14.0},
                "run3k": {"excellent": 13*60, "good": 14*60, "satisfactory": 16*60},
                "run5k": {"excellent": 22*60, "good": 24*60, "satisfactory": 27*60},
                "march5k": {"excellent": 44*60, "good": 49*60, "satisfactory": 54*60}
            }
        }
    
    def evaluate_level(self, course, exercise, result):
        if course not in self.standards:
            course = 3
        
        standards = self.standards[course][exercise]
        
        if exercise in ['run100m', 'run60m', 'shuttle10x10', 'run3k', 'run5k', 'march5k']:
            if result <= standards["excellent"]:
                return "excellent"
            elif result <= standards["good"]:
                return "good"
            elif result <= standards["satisfactory"]:
                return "satisfactory"
            else:
                return "fail"
        else:
            if result >= standards["excellent"]:
                return "excellent"
            elif result >= standards["good"]:
                return "good"
            elif result >= standards["satisfactory"]:
                return "satisfactory"
            else:
                return "fail"
    
    def get_quality_level(self, course, quality, results):
        if quality == "strength":
            exercises = ["pullups", "chinups", "pushups"]
        elif quality == "speed":
            exercises = ["run100m", "run60m", "shuttle10x10"]
        elif quality == "endurance":
            exercises = ["run3k", "run5k", "march5k"]
        else:
            return "satisfactory"
        
        levels = []
        for ex in exercises:
            if ex in results:
                level = self.evaluate_level(course, ex, results[ex])
                levels.append(level)
        
        if not levels:
            return "satisfactory"
        
        level_priority = ["fail", "satisfactory", "good", "excellent"]
        worst_level = level_priority[0]
        
        for level in level_priority:
            if level in levels:
                worst_level = level
                break
        
        return worst_level
    
    def generate_training(self, course, quality_levels, day_count):
        priorities = []
        
        for quality, level in quality_levels.items():
            if level == "fail":
                priorities.append((quality, 3))
            elif level == "satisfactory":
                priorities.append((quality, 2))
            elif level == "good":
                priorities.append((quality, 1))
            else:
                priorities.append((quality, 0))
        
        priorities.sort(key=lambda x: x[1], reverse=True)
        
        distribution = self.distribute_load(priorities, day_count)
        
        trainings = {}
        for i, (quality, priority) in enumerate(distribution):
            if i < day_count:
                date = datetime.date.today() + datetime.timedelta(days=i+1)
                trainings[date] = self.create_training_for_quality(quality, course)
        
        return trainings
    
    def distribute_load(self, priorities, day_count):
        distribution = []
        
        if day_count == 1:
            distribution = [("complex", 3)]
        elif day_count == 2:
            if len(priorities) >= 2:
                distribution = [priorities[0], (priorities[1][0], max(1, priorities[1][1]-1))]
            else:
                distribution = [priorities[0], (priorities[0][0], max(1, priorities[0][1]-1))]
        elif day_count == 3:
            for i in range(min(3, len(priorities))):
                distribution.append(priorities[i])
        elif day_count == 4:
            for i in range(len(priorities)):
                quality, priority = priorities[i]
                for _ in range(min(2 if quality == "strength" else 1, max(1, day_count//len(priorities)))):
                    if len(distribution) < day_count:
                        distribution.append((quality, priority))
        else:
            for i in range(len(priorities)):
                quality, priority = priorities[i]
                count = 2 if quality == "strength" and day_count >= 5 else 1
                for j in range(count):
                    if len(distribution) < day_count:
                        distribution.append((quality, priority))
        
        while len(distribution) < day_count:
            distribution.append(distribution[0])
        
        return distribution[:day_count]
    
    def create_training_for_quality(self, quality, course):
        if quality == "strength":
            return self.create_strength_training(course)
        elif quality == "endurance":
            return self.create_endurance_training(course)
        elif quality == "speed":
            return self.create_speed_training(course)
        else:
            return self.create_complex_training(course)
    
    def create_strength_training(self, course):
        training = "Силовая тренировка:\n"
        training += "1. Разминка (10-15 мин): легкий бег, динамическая растяжка\n"
        training += "2. Основная часть:\n"
        training += "   - Подтягивания: 4 подхода по 6-10 раз\n"
        training += "   - Подъем переворотом: 3 подхода по 4-6 раз\n"
        training += "   - Отжимания: 4 подхода по 10-15 раз\n"
        training += "   - Приседания: 3 подхода по 15-20 раз\n"
        training += "   - Планка: 3 подхода по 30-60 сек\n"
        training += "3. Заминка (5-10 мин): статическая растяжка\n"
        return training
    
    def create_endurance_training(self, course):
        training = "Тренировка на выносливость:\n"
        training += "1. Разминка (10-15 мин): легкий бег, динамическая растяжка\n"
        training += "2. Основная часть:\n"
        training += "   - Бег 3-5 км в умеренном темпе или интервальный бег\n"
        training += "   - 4-6 интервалов по 400-800 м с отдыхом 2-3 мин\n"
        training += "   - Марш-бросок с рюкзаком (по необходимости)\n"
        training += "3. Заминка (5-10 мин): растяжка, дыхательные упражнения\n"
        return training
    
    def create_speed_training(self, course):
        training = "Тренировка на быстроту:\n"
        training += "1. Разминка (10-15 мин): легкий бег, динамическая растяжка\n"
        training += "2. Основная часть:\n"
        training += "   - Спринты 30-60-100 м: 5-8 отрезков\n"
        training += "   - Челночный бег 10x10: 3-5 подходов\n"
        training += "   - Прыжки, ускорения, техника бега\n"
        training += "3. Заминка (5-10 мин): растяжка, дыхательные упражнения\n"
        return training
    
    def create_complex_training(self, course):
        training = "Комплексная тренировка:\n"
        training += "1. Разминка (10-15 мин): легкий бег, динамическая растяжка\n"
        training += "2. Основная часть:\n"
        training += "   - Подтягивания: 3 подхода по 5-8 раз\n"
        training += "   - Отжимания: 3 подхода по 8-12 раз\n"
        training += "   - Приседания: 3 подхода по 12-15 раз\n"
        training += "   - Бег 1000 м в умеренном темпе\n"
        training += "   - Челночный бег 10x10: 3 подхода\n"
        training += "3. Заминка (5-10 мин): растяжка, дыхательные упражнения\n"
        return training

class FitnessApp:
    """Основное приложение"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Будь первым!")
        self.root.geometry("800x600")
        
        self.theme_manager = ThemeManager()
        self.animation_manager = AnimationManager(root)
        self.training_generator = TrainingGenerator()
        
        self.course = None
        self.parameters = {}
        self.selected_days = set()
        self.trainings = {}
        
        self.create_widgets()
        self.apply_theme()
    
    def create_widgets(self):
        # Создаем меню для переключения темы
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Настройки", menu=settings_menu)
        settings_menu.add_command(label="Переключить тему", command=self.toggle_theme)
        
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.course_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.course_frame, text="Выбор курса")
        self.create_course_selection()
        
        self.params_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.params_frame, text="Параметры")
        self.parameter_frame = ParameterInputFrame(self.params_frame, self)
        self.parameter_frame.pack(fill=tk.BOTH, expand=True)
        
        self.calendar_frame = CalendarFrame(self.notebook, self)
        self.notebook.add(self.calendar_frame, text="Календарь")
        
        self.trainings_frame = TrainingsFrame(self.notebook, self)
        self.notebook.add(self.trainings_frame, text="Тренировки")
    
    def create_course_selection(self):
        header = ttk.Label(self.course_frame, text="Выберите курс обучения", 
                          font=("Arial", 16, "bold"))
        header.pack(pady=20)
        
        button_frame = ttk.Frame(self.course_frame)
        button_frame.pack(pady=20)
        
        self.course1_btn = ttk.Button(button_frame, text="1", 
                                     command=lambda: self.select_course(1))
        self.course1_btn.pack(side=tk.LEFT, padx=10)
        
        self.course2_btn = ttk.Button(button_frame, text="2", 
                                     command=lambda: self.select_course(2))
        self.course2_btn.pack(side=tk.LEFT, padx=10)
        
        self.course3_btn = ttk.Button(button_frame, text="3-5", 
                                     command=lambda: self.select_course(3))
        self.course3_btn.pack(side=tk.LEFT, padx=10)
        
        self.selected_course_label = ttk.Label(self.course_frame, text="")
        self.selected_course_label.pack(pady=10)
    
    def select_course(self, course):
        self.course = course
        self.selected_course_label.config(text=f"Выбран курс: {course}")
        print(f"Выбран курс: {course}")
    
    def get_training_for_date(self, date):
        return self.trainings.get(date, "Тренировка пока не назначена")
    
    def generate_trainings_for_selected_days(self):
        if not self.course or not self.calendar_frame.selected_days:
            return
        
        self.parameters = self.parameter_frame.get_parameters()
        
        quality_levels = {}
        quality_levels["strength"] = self.training_generator.get_quality_level(
            self.course, "strength", self.parameters)
        quality_levels["endurance"] = self.training_generator.get_quality_level(
            self.course, "endurance", self.parameters)
        quality_levels["speed"] = self.training_generator.get_quality_level(
            self.course, "speed", self.parameters)
        
        day_count = len(self.calendar_frame.selected_days)
        generated_trainings = self.training_generator.generate_training(
            self.course, quality_levels, day_count)
        
        sorted_days = sorted(self.calendar_frame.selected_days)
        for i, date in enumerate(sorted_days):
            if i < len(generated_trainings):
                gen_dates = sorted(generated_trainings.keys())
                if i < len(gen_dates):
                    self.trainings[date] = generated_trainings[gen_dates[i]]
        
        # Обновляем вкладку с тренировками
        self.trainings_frame.update_trainings()
    
    def toggle_theme(self):
        self.theme_manager.toggle_theme()
        self.apply_theme()
    
    def apply_theme(self):
        theme = self.theme_manager.get_theme()
        self.root.configure(bg=theme["bg"])
        self.apply_theme_recursive(self.root)
    
    def apply_theme_recursive(self, widget):
        self.theme_manager.apply_theme_to_widget(widget)
        
        for child in widget.winfo_children():
            self.apply_theme_recursive(child)

def main():
    root = tk.Tk()
    app = FitnessApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()