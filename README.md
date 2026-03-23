# 📝 Text Analyzer Pro

A professional, CLI-based text analysis tool built with Python. This tool allows for deep analysis of single text files or entire directories, providing statistical insights and performance optimization.

---

## 🚀 Features
* **Statistical Analysis:** Word count, sentence count, paragraph count, and character counts (with/without spaces).
* **Common Words:** Identifies the top 5 most frequent words in the text.
* **Read Time Estimation:** Calculates the estimated time to read based on an average WPM.
* **Batch Processing:** Supports analyzing all `.txt` files in a given directory automatically.
* **Memory Optimized:** Designed to handle large files by processing text line-by-line.
* **Unit Tested:** Includes a suite of tests to ensure accuracy across edge cases.

## 📁 Project Structure
* `text_analyzer.py` - The main entry point (Manager).
* `cli_manager.py` - Handles command-line arguments and user interface.
* `logic.py` - The core analysis engine containing all processing functions.
* `tests.py` - Unit tests for validating logic and handling edge cases.

## 🛠 Usage
Run the following commands in your terminal:

**Analyze a single file:**
```bash

python text_analyzer.py sample.txt
Analyze an entire folder:

Bash
python text_analyzer.py ./my_texts/
Run Unit Tests:

Bash
python tests.py
```
---
## 📝 מנתח טקסט מקצועי (Text Analyzer Pro)
כלי מקצועי לניתוח טקסט מבוסס Python, המאפשר ניתוח מעמיק של קבצים בודדים או תיקיות שלמות דרך שורת הפקודה (CLI). הכלי נבנה בדגש על יעילות ביצועים ודיוק.

## 🚀 תכונות עיקריות
ניתוח סטטיסטי: ספירת מילים, משפטים, פסקאות ותווים (עם ובלי רווחים).

מילים נפוצות: זיהוי 5 המילים המופיעות הכי הרבה בטקסט.

הערכת זמן קריאה: חישוב זמן קריאה משוער לפי קצב קריאה ממוצע.

עיבוד קבוצתי (Batch): תמיכה בסריקה וניתוח של כל קבצי ה-.txt בתיקייה נבחרת.

אופטימיזציה: עיבוד הטקסט מתבצע שורה-שורה לחיסכון בזיכרון (מתאים לקבצים גדולים).

בדיקות יחידה: מערך בדיקות אוטומטי לווידוא תקינות הלוגיקה במקרי קצה.

## 📁 מבנה הפרויקט
text_analyzer.py - קובץ ההרצה הראשי.

cli_manager.py - ניהול הארגומנטים והתקשורת עם המשתמש בטרמינל.

logic.py - "המוח" של המערכת המכיל את פונקציות הניתוח.

tests.py - קובץ בדיקות יחידה לווידוא דיוק המדידות.

## 🛠 אופן השימוש
הריצו את הפקודות הבאות בטרמינל:

ניתוח קובץ בודד:
```
Bash
python text_analyzer.py sample.txt
ניתוח תיקייה שלמה:

Bash
python text_analyzer.py ./my_texts/
הרצת בדיקות יחידה:

Bash
python tests.py
```