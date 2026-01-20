# Remove Background for Websites

מטרת סביבת העבודה: להסיר רקע מתמונות עבור אתרי אינטרנט, בצורה מקומית וחינמית, עם תהליך עקבי וניתן לשחזור.

## מבנה תיקיות
- `assets/raw/` — תמונות מקוריות (לא עורכים)
- `assets/processed/` — תוצאות עם רקע שקוף
- `assets/exports/` — גרסאות מותאמות לאתר (PNG/WebP דחוס)
- `docs/` — תיעוד ותהליכי QA
- `scripts/` — סקריפטים אוטומטיים

## כלים זמינים

### 1. rembg (ברירת מחדל)
כלי מבוסס U2Net, מתאים לרוב התמונות.

### 2. transparent-background (חלופי)
כלי מבוסס PyTorch, מתאים לאייקונים וגרפיקה מורכבת.

## התקנה
1. התקן Python 3.10+
2. מהתיקיה הראשית הרץ:
```bash
pip install -r requirements.txt
```

לכלי החלופי:
```bash
pip install transparent-background
```

## הרצה

### שיטה 1: rembg
```bash
python scripts/remove_background.py
```

### שיטה 2: transparent-background
```bash
python scripts/remove_bg_v2.py
```

## תהליך עבודה
1. העתק תמונות ל־`assets/raw/`
2. הרץ את אחד הסקריפטים
3. התוצרים יופיעו ב־`assets/processed/`
4. העתק את התוצאות לתיקיית images באתר היעד

## כללי איכות (QA)
- לוודא שקצוות נקיים (ללא הילות)
- לבדוק על רקעים כהים ובהירים
- לא לדרוס קבצי מקור
- לוודא שקיפות תקינה (Alpha channel)

## Naming Convention
פורמט מומלץ:
```
project_subject_size_v01.png
```

## פרויקטים שטופלו
- **Total Locksmith NY** — 19 תמונות עם הסרת רקע מוצלחת

## הערות
- אופטימיזציה ל־WebP תתבצע ב־`assets/exports/` בהתאם לצורך
- מומלץ לשמור גיבוי של התמונות המקוריות לפני עיבוד