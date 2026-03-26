# KLIL_P — Sample Python Dashboard (Tkinter)

דשבורד GUI פשוט בפייתון שמדגים חלון `tkinter` עם טבלה (`ttk.Treeview`) וכפתור רענון.

---

## תצוגה מקדימה

- חלון “Dashboard”
- טבלה עם נתוני דוגמה (ID, Name, Value)
- כפתור **Refresh** שמדפיס הודעת רענון לקונסול

> רוצה שאוסיף צילום מסך ל־README? שלח/י לי תמונה או אגיד לך איך לצלם ולהוסיף.

---

## דרישות

- Python 3.x
- `tkinter` (בדרך כלל מגיע מובנה עם Python ב־Windows)

בדיקה מהירה:

```bash
python --version
```

---

## התקנה

אין תלות חיצונית ואין צורך ב־`pip install`.

פשוט ודא/י שפייתון מותקן ושאפשר להריץ `python` מהטרמינל.

---

## הרצה

מתיקיית הפרויקט:

```bash
python dashboard.py
```

חלון הדשבורד ייפתח. לחיצה על **Refresh** תדפיס:

```text
Dashboard data refreshed!
```

---

## מבנה הפרויקט

```text
KLIL_P/
├─ dashboard.py   # אפליקציית Tkinter: חלון, טבלה וכפתור Refresh
└─ test.py        # קובץ בדיקה קטן (Hello, World!)
```

---

## התאמות נפוצות

- **שינוי נתוני הטבלה**: בתוך `dashboard.py` במשתנה `data`.
- **הוספת עמודות**: במשתנה `columns` ובכותרות ה־Treeview.
- **מימוש רענון אמיתי**: החלפת `print(...)` בתוך `refresh_data()` בלוגיקה שמעדכנת את הנתונים.

---

## רישיון

אם תרצה/י, אוכל להוסיף קובץ `LICENSE` (למשל MIT) ולעדכן כאן בהתאם.

