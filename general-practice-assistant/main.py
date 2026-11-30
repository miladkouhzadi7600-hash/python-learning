# -*- coding: utf-8 -*-
"""
دستیار مطب پزشک عمومی - نسخه آموزشی
این نرم‌افزار برای آموزش و آزمایش با داده‌های ساختگی است، نه استفاده بالینی.
"""
import sqlite3
from datetime import datetime

DB_NAME = "clinic_demo.db"

# عبارت‌های هشدار ساده؛ این فهرست کامل نیست و تشخیص اورژانس نمی‌دهد.
RED_FLAGS = [
    "درد شدید قفسه سینه", "تنگی نفس شدید", "بیهوشی", "خونریزی شدید",
    "ضعف ناگهانی یک طرف بدن", "اختلال ناگهانی گفتار", "تشنج"
]

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                symptoms TEXT NOT NULL,
                severity TEXT NOT NULL,
                visit_date TEXT NOT NULL
            )
        """)

def add_patient():
    print("\n--- ثبت مراجعه (فقط اطلاعات ساختگی) ---")
    name = input("نام بیمار آزمایشی: ").strip()
    if not name:
        print("نام را وارد کنید.")
        return
    age_text = input("سن: ").strip()
    try:
        age = int(age_text) if age_text else None
        if age is not None and not 0 <= age <= 120:
            print("سن باید بین ۰ تا ۱۲۰ باشد.")
            return
    except ValueError:
        print("سن باید عدد باشد.")
        return
    symptoms = input("شرح علائم: ").strip()
    if not symptoms:
        print("شرح علائم خالی است.")
        return
    print("شدت مراجعه:")
    print("1) خفیف")
    print("2) متوسط")
    print("3) شدید")
    choice = input("انتخاب (1/2/3): ").strip()
    severity_map = {"1": "خفیف", "2": "متوسط", "3": "شدید"}
    if choice not in severity_map:
        print("انتخاب نامعتبر.")
        return

    visit_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(
            "INSERT INTO patients (name, age, symptoms, severity, visit_date) VALUES (?, ?, ?, ?, ?)",
            (name, age, symptoms, severity_map[choice], visit_date)
        )
    print("\nپرونده آزمایشی ثبت شد.")

    if any(flag in symptoms for flag in RED_FLAGS) or choice == "3":
        print("\n*** هشدار ایمنی ***")
        print("عبارت هشدار یا شدت شدید انتخاب شده است.")
        print("این برنامه وضعیت را تشخیص نمی‌دهد؛ در صورت احتمال خطر فوری،")
        print("با خدمات اورژانس محلی تماس بگیرید و ارزیابی فوری پزشکی بگیرید.")
    elif choice == "2":
        print("راهنمای عمومی: ارزیابی توسط پزشک در زمان مناسب توصیه می‌شود.")
    else:
        print("راهنمای عمومی: علائم را پیگیری کنید؛ در صورت بدتر شدن یا ماندگاری،")
        print("برای ارزیابی پزشکی مراجعه کنید.")
    print("این نسخه تشخیص بیماری یا پیشنهاد دارو ارائه نمی‌کند.")

def search_patient():
    term = input("\nنام یا بخشی از نام بیمار آزمایشی را وارد کنید: ").strip()
    if not term:
        print("عبارت جستجو خالی است.")
        return
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            "SELECT id, name, age, symptoms, severity, visit_date FROM patients WHERE name LIKE ? ORDER BY id DESC",
            (f"%{term}%",)
        ).fetchall()
    if not rows:
        print("موردی پیدا نشد.")
        return
    print("\n--- نتایج جستجو ---")
    for row in rows:
        pid, name, age, symptoms, severity, date = row
        print(f"\nشماره پرونده: {pid} | نام: {name} | سن: {age or 'ثبت نشده'}")
        print(f"تاریخ: {date} | شدت: {severity}")
        print(f"علائم: {symptoms}")

def list_patients():
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            "SELECT id, name, age, severity, visit_date FROM patients ORDER BY id DESC"
        ).fetchall()
    if not rows:
        print("\nهنوز پرونده آزمایشی ثبت نشده است.")
        return
    print("\n--- فهرست مراجعه‌های آزمایشی ---")
    for pid, name, age, severity, date in rows:
        print(f"#{pid} | {name} | سن: {age or '—'} | شدت: {severity} | {date}")

def main():
    init_db()
    while True:
        print("\n" + "=" * 42)
        print("   دستیار مطب پزشک عمومی - نسخه آزمایشی")
        print("=" * 42)
        print("1) ثبت مراجعه جدید")
        print("2) جستجوی بیمار")
        print("3) نمایش فهرست مراجعه‌ها")
        print("4) خروج")
        choice = input("گزینه موردنظر: ").strip()
        if choice == "1":
            add_patient()
        elif choice == "2":
            search_patient()
        elif choice == "3":
            list_patients()
        elif choice == "4":
            print("خروج. موفق باشید!")
            break
        else:
            print("گزینه نامعتبر؛ دوباره تلاش کنید.")

if __name__ == "__main__":
    main()
