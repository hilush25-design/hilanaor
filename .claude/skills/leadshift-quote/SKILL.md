---
name: leadshift-quote
description: Creates a price quote (הצעת מחיר) for Hila Naor / LeadShift AI. Use whenever Hila asks for a quote, הצעת מחיר, or pricing document for a client (AI Ready diagnostic day, ליווי בכירים, workshop, etc.). Always builds from her fixed Google Drive template, never from scratch.
---

# הצעת מחיר של LeadShift AI (הילה נאור)

לכל הצעת מחיר יש פורמט קבוע. **לא בונים הצעה מאפס ולא משנים את העיצוב או הטקסט.**
התבנית כוללת גם עמוד אחרון "אודות הילה נאור" עם התמונה של הילה והלוגואים של הלקוחות ("בין לקוחותינו").
הילה דורשת שהעמוד הזה יופיע **בכל** הצעה, כי ארגונים מעבירים הצעות הלאה וצריך לראות מי היא.

## התבניות ב-Google Drive

| סוג הצעה | שם הקובץ ב-Drive | File ID |
|---|---|---|
| יום אבחון AI Ready (‏7,500 ₪ + מע"מ) | LeadShift AI \| הצעת מחיר AI Ready \| תבנית לעריכה | `13UmFyx03A74UcTc4f_A6JvDC6GNKLHiMMNZlceSnteQ` |
| ליווי בכירים (דוגמה קודמת, 6,500 ₪ + מע"מ לחודש) | LeadShift AI \| הצעת מחיר \| ליווי בכירים | `1ig7-OS-umS1HBcfsElopGfnuDtNumU-RFAcsfn0cjIY` |

אם ה-ID לא נמצא, חפשי ב-Drive: `title contains 'LeadShift AI' and title contains 'הצעת מחיר'`.

## שלבים

1. הורדת התבנית כ-docx:
   `mcp__Google_Drive__download_file_content` עם ה-fileId ו-
   `exportMimeType: application/vnd.openxmlformats-officedocument.wordprocessingml.document`.
2. מילוי פרטי הלקוח (תאריך, לקוח/ארגון, איש קשר):
   ```bash
   python3 -I .claude/skills/leadshift-quote/scripts/fill_quote.py TEMPLATE.docx \
     "quotes/LeadShift AI - הצעת מחיר AI Ready - <לקוח>.docx" \
     --date DD/MM/YYYY --client "<ארגון>" --contact "<איש קשר>"
   ```
3. המרה ל-PDF: `soffice --headless --convert-to pdf "<file>.docx"` (מתוך תיקיית quotes).
4. בדיקה ויזואלית: לרנדר את העמוד הראשון והאחרון ולוודא שהפרטים נכנסו ושעמוד "אודות הילה נאור" עם התמונה והלקוחות קיים.
5. לשלוח להילה את ה-PDF (לשליחה ללקוח) ואת ה-docx (לעריכה).

## כללים

- מחירים תמיד **בשקלים (₪)**, "בתוספת מע״מ כדין". לא דולר.
- לא לשנות את תיאור התהליך, התנאים, הביטולים או הסודיות. זה הנוסח של הילה.
- אם המחיר או התהליך שונים מהתבנית (שירות אחר), לשנות רק את הסעיף הרלוונטי ולשמור על אותו מבנה וסגנון, ולציין להילה מה שונה.
- השורה "תנאי התשלום שסוכמו ליתרה" נשארת ריקה, אלא אם הילה מסרה תנאים.
- לא לשלוח את ההצעה ללקוח בלי אישור מפורש. מותר להציע טיוטת Gmail.
- פרטי קשר של הילה: 050-4401565.
