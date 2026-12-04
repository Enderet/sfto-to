import tkinter as tk
from tkinter import ttk, messagebox
import random

# === БАЗА ПОДАРКОВ ===
GIFTS = [
    # Для мамы
    {"name": "Набор ароматических свечей", "cat": "Мама", "price": 1500, "desc": "Уютные свечи с запахом хвои и корицы."},
    {"name": "Шёлковый платок", "cat": "Мама", "price": 3000, "desc": "Элегантный аксессуар в зимних тонах."},
    {"name": "Курс онлайн-йоги", "cat": "Мама", "price": 2500, "desc": "Подарочный сертификат на 3 месяца."},
    {"name": "Кашемировый шарф", "cat": "Мама", "price": 4500, "desc": "Тёплый и мягкий, согреет в морозы."},

    # Для папы
    {"name": "Мультитул Leatherman", "cat": "Папа", "price": 7000, "desc": "Надёжный помощник на все случаи жизни."},
    {"name": "Набор для барбекю", "cat": "Папа", "price": 3500, "desc": "Щипцы, кисть, фартук и специи."},
    {"name": "Умная колонка", "cat": "Папа", "price": 6000, "desc": "Музыка, новости и управление домом."},
    {"name": "Подписка на аудиокниги", "cat": "Папа", "price": 2000, "desc": "Год доступа к библиотеке."},

    # Для друга / подруги
    {"name": "Настольная игра", "cat": "Друг", "price": 2000, "desc": "«Имаджинариум» или «Кодовые имена»."},
    {"name": "Беспроводные наушники", "cat": "Друг", "price": 5000, "desc": "Отличный звук и свобода движений."},
    {"name": "Термокружка", "cat": "Друг", "price": 1200, "desc": "Держит тепло до 8 часов."},
    {"name": "Сертификат в книжный", "cat": "Друг", "price": 1500, "desc": "Пусть сам выберет, что почитать."},

    # Для ребёнка
    {"name": "Конструктор LEGO", "cat": "Ребёнок", "price": 4000, "desc": "Развивает логику и фантазию."},
    {"name": "Набор для опытов", "cat": "Ребёнок", "price": 1800, "desc": "Маленький учёный в восторге!"},
    {"name": "Плюшевая игрушка", "cat": "Ребёнок", "price": 1500, "desc": "Мягкий друг на всю зиму."},
    {"name": "Книга сказок", "cat": "Ребёнок", "price": 900, "desc": "Иллюстрированное издание классики."},

    # Для коллеги
    {"name": "Коробка хорошего чая", "cat": "Коллега", "price": 1000, "desc": "Ассорти из 12 сортов."},
    {"name": "Ежедневник", "cat": "Коллега", "price": 1200, "desc": "Кожаная обложка, плотная бумага."},
    {"name": "Набор шоколада ручной работы", "cat": "Коллега", "price": 1500, "desc": "12 конфет с разными начинками."},
    {"name": "Антистресс игрушка", "cat": "Коллега", "price": 600, "desc": "Милая мелочь для рабочего стола."},

    # Для второй половинки
    {"name": "Ужин при свечах", "cat": "Любимый(ая)", "price": 3000, "desc": "Романтический вечер дома или в ресторане."},
    {"name": "Парные свитера", "cat": "Любимый(ая)", "price": 5000, "desc": "Одинаковые, с новогодним узором."},
    {"name": "Фотокнига", "cat": "Любимый(ая)", "price": 2500, "desc": "Самые тёплые моменты года."},
    {"name": "Билет на концерт", "cat": "Любимый(ая)", "price": 4000, "desc": "На любимого исполнителя."},
]

CATEGORIES = ["Все", "Мама", "Папа", "Друг", "Ребёнок", "Коллега", "Любимый(ая)"]


class SnowCanvas(tk.Canvas):
    """Фон с падающими снежинками."""
    def __init__(self, parent, width, height):
        super().__init__(parent, width=width, height=height,
                         bg="#0b3d2e", highlightthickness=0)
        self.width = width
        self.height = height
        self.flakes = [
            {"x": random.randint(0, width),
             "y": random.randint(0, height),
             "r": random.randint(1, 3),
             "v": random.uniform(0.5, 2.0)}
            for _ in range(80)
        ]
        self.animate()

    def animate(self):
        self.delete("snow")
        for f in self.flakes:
            f["y"] += f["v"]
            if f["y"] > self.height:
                f["y"] = 0
                f["x"] = random.randint(0, self.width)
            self.create_oval(f["x"], f["y"], f["x"] + f["r"] * 2,
                             f["y"] + f["r"] * 2,
                             fill="white", outline="", tags="snow")
        self.after(60, self.animate)


class GiftApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎅 Новогодний помощник по подаркам")
        self.geometry("720x560")
        self.resizable(False, False)
        self.configure(bg="#0b3d2e")

        # Фон со снежинками
        self.bg = SnowCanvas(self, 720, 560)
        self.bg.place(x=0, y=0)

        # Основная рамка
        self.frame = tk.Frame(self, bg="#ffffff", padx=25, pady=25)
        self.frame.place(relx=0.5, rely=0.5, anchor="center", width=620, height=480)

        # Заголовок
        tk.Label(self.frame, text="🎄 Что подарить на Новый год? 🎁",
                 font=("Segoe UI", 20, "bold"), fg="#b91c1c",
                 bg="#ffffff").pack(pady=(0, 15))

        # Категория
        tk.Label(self.frame, text="Кому ищем подарок?",
                 font=("Segoe UI", 12), fg="#333", bg="#ffffff").pack(anchor="w")
        self.cat_var = tk.StringVar(value="Все")
        self.cat_cb = ttk.Combobox(self.frame, textvariable=self.cat_var,
                                   values=CATEGORIES, state="readonly", width=25)
        self.cat_cb.pack(anchor="w", pady=(5, 15))

        # Бюджет
        tk.Label(self.frame, text="Максимальный бюджет (₽):",
                 font=("Segoe UI", 12), fg="#333", bg="#ffffff").pack(anchor="w")
        self.budget_var = tk.IntVar(value=10000)
        self.budget_scale = tk.Scale(self.frame, from_=500, to=15000,
                                     resolution=500, orient="horizontal",
                                     variable=self.budget_var,
                                     bg="#ffffff", fg="#0b3d2e",
                                     troughcolor="#e5e7eb",
                                     highlightthickness=0, length=560)
        self.budget_scale.pack(anchor="w", pady=(5, 15))

        # Кнопки
        btns = tk.Frame(self.frame, bg="#ffffff")
        btns.pack(pady=5)

        tk.Button(btns, text="✨ Предложить подарок",
                  font=("Segoe UI", 12, "bold"),
                  bg="#b91c1c", fg="white", activebackground="#991b1b",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=self.suggest).pack(side="left", padx=5)

        tk.Button(btns, text="🎲 Случайный из всех",
                  font=("Segoe UI", 12),
                  bg="#15803d", fg="white", activebackground="#166534",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=self.random_any).pack(side="left", padx=5)

        # Результат
        self.result_frame = tk.Frame(self.frame, bg="#fef2f2",
                                     bd=2, relief="groove", padx=15, pady=15)
        self.result_frame.pack(fill="both", expand=True, pady=15)

        self.title_lbl = tk.Label(self.result_frame, text="Нажмите кнопку, чтобы начать 🎁",
                                  font=("Segoe UI", 14, "bold"),
                                  fg="#b91c1c", bg="#fef2f2", wraplength=540)
        self.title_lbl.pack(anchor="w")

        self.desc_lbl = tk.Label(self.result_frame,
                                 text="Выберите категорию и бюджет — мы подберём идеальный вариант!",
                                 font=("Segoe UI", 11), fg="#333",
                                 bg="#fef2f2", wraplength=540, justify="left")
        self.desc_lbl.pack(anchor="w", pady=(8, 0))

        self.price_lbl = tk.Label(self.result_frame, text="",
                                  font=("Segoe UI", 12, "bold"),
                                  fg="#15803d", bg="#fef2f2")
        self.price_lbl.pack(anchor="e", pady=(10, 0))

    def _show(self, gift):
        self.title_lbl.config(text=f"🎁 {gift['name']}")
        self.desc_lbl.config(text=f"{gift['desc']}\n\n👤 Кому: {gift['cat']}")
        self.price_lbl.config(text=f"💰 Цена: {gift['price']} ₽")

    def suggest(self):
        cat = self.cat_var.get()
        budget = self.budget_var.get()
        pool = [g for g in GIFTS if g["price"] <= budget
                and (cat == "Все" or g["cat"] == cat)]
        if not pool:
            messagebox.showinfo("Увы 😢",
                                "Под подарков под ваши условия не нашлось.\n"
                                "Попробуйте увеличить бюджет или сменить категорию.")
            return
        self._show(random.choice(pool))

    def random_any(self):
        self._show(random.choice(GIFTS))


if __name__ == "__main__":
    app = GiftApp()
    app.mainloop()