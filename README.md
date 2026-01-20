# Remove Background for Websites

מטרת סביבת העבודה: להסיר רקע מתמונות עבור אתרי אינטרנט, בצורה מקומית וחינמית, עם תהליך עקבי וניתן לשחזור.

## מבנה תיקיות
- assets/raw/ — תמונות מקוריות (לא עורכים)
- assets/processed/ — תוצאות עם רקע שקוף
- assets/exports/ — גרסאות מותאמות לאתר (PNG/WebP דחוס)
- docs/ — תיעוד ותהליכי QA
- scripts/ — סקריפטים אוטומטיים

## כלי חינמי לוקאלי
נשתמש ב‑`rembg` (חינמי, רץ לוקאלית) להסרת רקע.

### התקנה
1. התקן Python 3.10+.
2. מהתיקיה הראשית הרץ:
   - `pip install -r requirements.txt`

### הרצה
- העתק תמונות ל‑`assets/raw/`
- הרץ:
  - `python scripts/remove_background.py`
- התוצרים יופיעו ב‑`assets/processed/`

## כללי איכות (QA)
- לוודא שקצוות נקיים (ללא הילות).
- לבדוק על רקעים כהים ובהירים.
- לא לדרוס קבצי מקור.

## Naming
פורמט מומלץ:
`project_subject_size_v01.png`

## הערות
הוספה נוספת של אופטימיזציה ל‑WebP תתבצע ב‑`assets/exports/` בהתאם לצורך.