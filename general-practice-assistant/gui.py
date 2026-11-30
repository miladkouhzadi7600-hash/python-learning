# -*- coding: utf-8 -*-
"""
دستیار مطب پزشک عمومی - رابط گرافیکی نمونه آموزشی
فقط با داده ساختگی استفاده شود؛ این برنامه تشخیص یا نسخه صادر نمی‌کند.
"""
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

DB_NAME = "clinic_demo.db"

def init_db():
    with sqlite3.connect(DB_NAME) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                symptoms TEXT NOT NULL,
                severity TEXT NOT NULL,
                visit_date TEXT NOT NULL
            )
        """)

def save_visit():
    name = name_var.get().strip()
    age_text = age_var.get().strip()
    symptoms = symptoms_text.get("1.0", "end").strip()
    severity = severity_var.get()

    if not name or not symptoms:
        messagebox.showwarning("اطلاعات ناقص", "نام بیمار و شرح علائم را وارد کنید.")
        return
    try:
        age = int(age_text) if age_text else None
        if age is not None and not 0 <= age <= 120:
            raise ValueError
    except ValueError:
        messagebox.showerror("سن نامعتبر", "سن باید عددی بین ۰ تا ۱۲۰ باشد.")
        return
    if not severity:
        messagebox.showwarning("انتخاب شدت", "شدت را انتخاب کنید.")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    with sqlite3.connect(DB_NAME) as con:
        con.execute(
            "INSERT INTO patients (name, age, symptoms, severity, visit_date) VALUES (?, ?, ?, ?, ?)",
            (name, age, symptoms, severity, date)
        )
    messagebox.showinfo("ثبت شد", "مراجعه آزمایشی در دیتابیس ذخیره شد.")
    clear_form()
    refresh_list()

def clear_form():
    name_var.set("")
    age_var.set("")
    severity_var.set("")
    symptoms_text.delete("1.0", "end")

def refresh_list(search=""):
    for item in table.get_children():
        table.delete(item)
    with sqlite3.connect(DB_NAME) as con:
        rows = con.execute(
            "SELECT id, name, age, severity, visit_date FROM patients WHERE name LIKE ? ORDER BY id DESC",
            (f"%{search}%",)
        ).fetchall()
    for row in rows:
        table.insert("", "end", values=row)

def search_records():
    refresh_list(search_var.get().strip())

def show_summary():
    symptoms = symptoms_text.get("1.0", "end").strip()
    severity = severity_var.get()
    if not symptoms or not severity:
        messagebox.showwarning("اطلاعات لازم", "شرح علائم و شدت را وارد کنید.")
        return
    # گزارش صرفاً ساختاریافته و آموزشی است؛ هیچ تشخیص یا درمانی ارائه نمی‌کند.
    if severity == "شدید":
        advice = "شدت شدید انتخاب شده: ارزیابی فوری پزشکی لازم است. در خطر فوری با اورژانس محلی تماس بگیرید."
    elif severity == "متوسط":
        advice = "شدت متوسط انتخاب شده: ارزیابی پزشک در زمان مناسب توصیه می‌شود."
    else:
        advice = "شدت خفیف انتخاب شده: علائم را پایش کنید و در صورت تداوم، بدترشدن یا ظهور علائم هشدار به پزشک مراجعه کنید."
    summary = (
        f"نام: {name_var.get().strip() or 'ثبت نشده'}\n"
        f"سن: {age_var.get().strip() or 'ثبت نشده'}\n"
        f"شدت انتخاب‌شده: {severity}\n\n"
        f"شرح علائم:\n{symptoms}\n\n"
        f"راهنمای عمومی:\n{advice}\n\n"
        "این نرم‌افزار تشخیص نمی‌دهد و دارو پیشنهاد نمی‌کند. گزارش باید توسط پزشک بررسی شود."
    )
    messagebox.showinfo("گزارش اولیه - نمونه آموزشی", summary)

init_db()
root = tk.Tk()
root.title("دستیار مطب پزشک عمومی | نمونه آموزشی")
root.geometry("900x680")
root.minsize(760, 600)

header = tk.Label(root, text="دستیار مطب پزشک عمومی", font=("Tahoma", 18, "bold"), pady=12)
header.pack(fill="x")
warning = tk.Label(root, text="نسخه آموزشی — فقط اطلاعات ساختگی وارد کنید؛ برای تشخیص و درمان واقعی نیست.",
                   fg="#a12626", font=("Tahoma", 10, "bold"))
warning.pack(fill="x", pady=(0, 8))

form = ttk.LabelFrame(root, text="ثبت مراجعه آزمایشی", padding=12)
form.pack(fill="x", padx=12, pady=8)

name_var = tk.StringVar()
age_var = tk.StringVar()
severity_var = tk.StringVar()
search_var = tk.StringVar()

ttk.Label(form, text="نام بیمار (ساختگی):").grid(row=0, column=0, padx=6, pady=6, sticky="e")
ttk.Entry(form, textvariable=name_var, width=34).grid(row=0, column=1, padx=6, pady=6, sticky="w")
ttk.Label(form, text="سن:").grid(row=0, column=2, padx=6, pady=6, sticky="e")
ttk.Entry(form, textvariable=age_var, width=12).grid(row=0, column=3, padx=6, pady=6, sticky="w")

ttk.Label(form, text="شدت (انتخاب پزشک/کاربر):").grid(row=1, column=0, padx=6, pady=6, sticky="e")
severity_box = ttk.Combobox(form, textvariable=severity_var, values=("خفیف", "متوسط", "شدید"),
                            state="readonly", width=18)
severity_box.grid(row=1, column=1, padx=6, pady=6, sticky="w")

ttk.Label(form, text="شرح علائم:").grid(row=2, column=0, padx=6, pady=6, sticky="ne")
symptoms_text = tk.Text(form, height=5, width=68, font=("Tahoma", 10), wrap="word")
symptoms_text.grid(row=2, column=1, columnspan=3, padx=6, pady=6, sticky="ew")

buttons = ttk.Frame(form)
buttons.grid(row=3, column=0, columnspan=4, pady=8)
ttk.Button(buttons, text="ثبت مراجعه", command=save_visit).pack(side="left", padx=5)
ttk.Button(buttons, text="گزارش اولیه", command=show_summary).pack(side="left", padx=5)
ttk.Button(buttons, text="پاک کردن فرم", command=clear_form).pack(side="left", padx=5)

records = ttk.LabelFrame(root, text="جستجو و فهرست مراجعه‌های آزمایشی", padding=10)
records.pack(fill="both", expand=True, padx=12, pady=8)

searchbar = ttk.Frame(records)
searchbar.pack(fill="x", pady=(0, 8))
ttk.Label(searchbar, text="جستجو بر اساس نام:").pack(side="left", padx=5)
ttk.Entry(searchbar, textvariable=search_var, width=28).pack(side="left", padx=5)
ttk.Button(searchbar, text="جستجو", command=search_records).pack(side="left", padx=5)
ttk.Button(searchbar, text="نمایش همه", command=lambda: refresh_list()).pack(side="left", padx=5)

columns = ("id", "name", "age", "severity", "date")
table = ttk.Treeview(records, columns=columns, show="headings", height=10)
titles = {"id": "شماره", "name": "نام", "age": "سن", "severity": "شدت", "date": "تاریخ مراجعه"}
widths = {"id": 60, "name": 180, "age": 70, "severity": 100, "date": 170}
for col in columns:
    table.heading(col, text=titles[col])
    table.column(col, width=widths[col], anchor="center")
table.pack(fill="both", expand=True)

refresh_list()
root.mainloop()
