import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
from datetime import datetime
import random

# Папка для "фото" (просто пустые файлы для имитации)
PHOTOS_DIR = "operators"
os.makedirs(PHOTOS_DIR, exist_ok=True)

# Файл базы операторов
DB_FILE = "operators_db.csv"

# Инициализация csv если файла нет
if not os.path.exists(DB_FILE):
    with open(DB_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "last_name", "first_name", "middle_name", "age", "date", "time", "photo_path"])


def get_next_id():
    if not os.path.exists(DB_FILE):
        return 1
    with open(DB_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
        if len(rows) <= 1:
            return 1
        last_id = int(rows[-1][0])
        return last_id + 1


class NeuroBobodrApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Нейробобобдр")
        self.root.geometry("780x520")
        self.root.resizable(False, False)

        self.current_operator = None
        self.is_authorized = False

        self.show_start_window()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ─── Окно №1 ─ Стартовое ───────────────────────────────────────
    def show_start_window(self):
        self.clear_window()
        self.root.configure(bg="#f0f0f0")

        frame = tk.Frame(self.root, bg="#f0f0f0")
        frame.pack(expand=True)

        tk.Label(frame, text="Выберите необходимые действия", font=("Arial", 16, "bold"),
                 bg="#f0f0f0").pack(pady=30)

        btn_reg = tk.Button(frame, text="Регистрация", font=("Arial", 14), width=18, height=2,
                            bg="#4CAF50", fg="white", command=self.show_registration)
        btn_reg.pack(pady=10)

        btn_auth = tk.Button(frame, text="Авторизация", font=("Arial", 14), width=18, height=2,
                             bg="#2196F3", fg="white", command=self.show_authorization)
        btn_auth.pack(pady=10)

    # ─── Регистрация (Форма №1) ─────────────────────────────────────
    def show_registration(self):
        self.clear_window()

        main_frame = tk.Frame(self.root, bg="#4CAF50")
        main_frame.pack(fill="both", expand=True)

        tk.Label(main_frame, text="Нейробобобдр", font=("Arial", 24, "bold"),
                 bg="#4CAF50", fg="white").pack(pady=10)

        tk.Label(main_frame, text="Программа для мониторинга состояния водителей",
                 bg="#4CAF50", fg="white", font=("Arial", 12)).pack()

        content = tk.Frame(main_frame, bg="white")
        content.pack(pady=20, padx=20, fill="both", expand=True)

        left = tk.LabelFrame(content, text="Регистрация оператора", bg="white")
        left.pack(side="left", padx=10, pady=10, fill="y")

        tk.Label(left, text="Фамилия", bg="white").grid(row=0, column=0, sticky="w", padx=5, pady=3)
        self.ent_last = tk.Entry(left, width=25)
        self.ent_last.grid(row=0, column=1, pady=3)

        tk.Label(left, text="Имя", bg="white").grid(row=1, column=0, sticky="w", padx=5, pady=3)
        self.ent_first = tk.Entry(left, width=25)
        self.ent_first.grid(row=1, column=1, pady=3)

        tk.Label(left, text="Отчество", bg="white").grid(row=2, column=0, sticky="w", padx=5, pady=3)
        self.ent_middle = tk.Entry(left, width=25)
        self.ent_middle.grid(row=2, column=1, pady=3)

        tk.Label(left, text="Возраст", bg="white").grid(row=3, column=0, sticky="w", padx=5, pady=3)
        self.ent_age = tk.Entry(left, width=25)
        self.ent_age.grid(row=3, column=1, pady=3)

        tk.Button(left, text="Записать", bg="#FFC107", command=self.try_register).grid(row=4, column=0, columnspan=2, pady=15)

        # Имитация камеры + статус
        right = tk.LabelFrame(content, text="Идентификация", bg="white")
        right.pack(side="left", padx=10, pady=10, fill="both", expand=True)

        self.lbl_camera = tk.Label(right, text="[ КАМЕРА ]\n\n(здесь должна быть камера)\n\nимитация снимка", bg="#e0e0e0", fg="black",
                                   width=30, height=12, font=("Arial", 11))
        self.lbl_camera.pack(pady=10)

        self.lbl_status = tk.Label(right, text="Ожидание записи...", fg="gray", bg="white", font=("Arial", 12))
        self.lbl_status.pack(pady=5)

        bottom = tk.Frame(content, bg="white")
        bottom.pack(side="bottom", fill="x", pady=10)

        self.btn_next_reg = tk.Button(bottom, text="Далее", state="disabled", width=15, command=self.show_driver_monitor)
        self.btn_next_reg.pack()

    def try_register(self):
        last = self.ent_last.get().strip()
        first = self.ent_first.get().strip()
        middle = self.ent_middle.get().strip()
        age_str = self.ent_age.get().strip()

        if not last or not first:
            messagebox.showwarning("Ошибка", "Фамилия и Имя — обязательные поля")
            return

        try:
            age = int(age_str)
            if age < 16 or age > 90:
                raise ValueError
        except:
            messagebox.showwarning("Ошибка", "Возраст должен быть числом от 16 до 90")
            return

        now = datetime.now()
        date_str = now.strftime("%d-%m-%Y")
        time_str = now.strftime("%H:%M:%S")

        new_id = get_next_id()

        # Имитация фото
        photo_name = f"ID_{new_id:06d}.jpg"
        photo_path = os.path.join(PHOTOS_DIR, photo_name)
        open(photo_path, "w").close()   # пустой файл — заглушка

        # Запись в csv
        row = [new_id, last, first, middle or "", age, date_str, time_str, photo_path]

        with open(DB_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row)

        # Имитация результата распознавания (70% успех)
        if random.random() < 0.7:
            self.lbl_status.config(text=f"Оператор определён ✓\nID {new_id}", fg="green")
            self.btn_next_reg.config(state="normal")
            messagebox.showinfo("Успех", f"Оператор зарегистрирован\nID = {new_id}")
        else:
            self.lbl_status.config(text="Оператор НЕ определён ✗", fg="red")
            messagebox.showerror("Неудача", "Не удалось распознать лицо.\nПопробуйте снова.")
            self.btn_next_reg.config(state="disabled")

    # ─── Авторизация (Окно №2) ──────────────────────────────────────
    def show_authorization(self):
        self.clear_window()

        frame = tk.Frame(self.root, bg="#f0f0f0")
        frame.pack(expand=True, pady=80)

        tk.Label(frame, text="Авторизация оператора", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=20)
        tk.Label(frame, text="введите ID", bg="#f0f0f0").pack()

        self.ent_id_auth = tk.Entry(frame, font=("Arial", 16), justify="center", width=20)
        self.ent_id_auth.pack(pady=15)

        tk.Button(frame, text="Авторизоваться", font=("Arial", 14), bg="#2196F3", fg="white",
                  command=self.try_authorize).pack(pady=20)

    def try_authorize(self):
        id_str = self.ent_id_auth.get().strip()
        if not id_str.isdigit():
            messagebox.showwarning("Ошибка", "ID должен состоять только из цифр")
            return

        target_id = int(id_str)

        found = False
        with open(DB_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if int(row["id"]) == target_id:
                    self.current_operator = row
                    found = True
                    break

        if not found:
            messagebox.showerror("Ошибка", f"Оператор с ID {target_id} не найден")
            return

        # Имитация проверки лица
        success = random.random() < 0.75
        if success:
            self.show_driver_monitor()
        else:
            messagebox.showerror("Неудача", "Не удалось подтвердить личность.\nПопробуйте снова.")
            self.show_authorization()   # возвращаемся в окно ввода ID

    # ─── Основное окно мониторинга (после успешной авторизации/регистрации) ───
    def show_driver_monitor(self):
        self.clear_window()
        self.is_authorized = True

        main_frame = tk.Frame(self.root, bg="#4CAF50")
        main_frame.pack(fill="both", expand=True)

        tk.Label(main_frame, text="Нейробобобдр", font=("Arial", 22, "bold"),
                 bg="#4CAF50", fg="white").pack(pady=8)

        tk.Label(main_frame, text="Программа для мониторинга состояния водителей",
                 bg="#4CAF50", fg="white").pack()

        content = tk.Frame(main_frame, bg="white")
        content.pack(pady=15, padx=20, fill="both", expand=True)

        # Левая часть — информация
        left = tk.LabelFrame(content, text="Информация оператора", bg="white")
        left.pack(side="left", padx=10, fill="y")

        op = self.current_operator
        name = f"{op['last_name']} {op['first_name']} {op.get('middle_name','')}".strip()
        tk.Label(left, text=name, font=("Arial", 14, "bold"), bg="white").pack(pady=5)
        tk.Label(left, text=f"{op['age']} лет", bg="white").pack()
        tk.Label(left, text=f"ID {op['id']}", font=("Arial", 12), fg="#2E7D32", bg="white").pack(pady=8)

        now = datetime.now()
        tk.Label(left, text=f"Дата/время: {now.strftime('%d.%m.%Y / %H:%M:%S')}", bg="white").pack(anchor="w", padx=10)
        tk.Label(left, text="Время запуска ПО: " + now.strftime("%H:%M:%S"), bg="white").pack(anchor="w", padx=10)
        tk.Label(left, text="Время в дороге: 00:00:00", bg="white").pack(anchor="w", padx=10)
        tk.Label(left, text="Оставшееся время: 09:00:00", fg="#d32f2f", bg="white").pack(anchor="w", padx=10, pady=5)

        # Камера имитация
        cam_frame = tk.LabelFrame(content, text="Идентификация", bg="white")
        cam_frame.pack(side="left", padx=10, fill="both", expand=True)

        tk.Label(cam_frame, text="[ КАМЕРА ]\n\n(распознавание лица)\n\nимитация", bg="#e0f7fa",
                 width=35, height=14, font=("Arial", 11)).pack(pady=15)

        # Статус
        status_frame = tk.LabelFrame(content, text="Информационный блок", bg="white")
        status_frame.pack(side="right", padx=10, fill="y")

        tk.Label(status_frame, text="Оператор определён ✓", fg="green", font=("Arial", 14, "bold"), bg="white").pack(pady=30)
        tk.Label(status_frame, text=f"ID {op['id']}", bg="#c8e6c9", fg="#1b5e20",
                 font=("Arial", 18, "bold"), width=18).pack(pady=10)

        tk.Button(status_frame, text="Далее", font=("Arial", 14), bg="#4CAF50", fg="white",
                  width=15, command=lambda: messagebox.showinfo("Демо", "Запуск мониторинга начат (демо-режим)")).pack(pady=40)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = NeuroBobodrApp(root)
    root.mainloop()