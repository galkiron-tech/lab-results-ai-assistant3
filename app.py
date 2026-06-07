import streamlit as st
import pandas as pd

# ─── Page config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MedExplain AI | מערכת AI להסבר תוצאות בדיקות דם",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Global CSS (RTL + Clalit-inspired palette) ──────────────────────────────
st.markdown("""
<style>
/* ── Import ── */
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700&display=swap');

/* ── Base RTL ── */
* { direction: rtl; text-align: right; font-family: 'Heebo', sans-serif; }
html, body, [class*="css"] { direction: rtl; }

/* ── Root palette ── */
:root {
  --primary:   #2A9D8F;
  --primary-l: #E8F7F5;
  --accent:    #264653;
  --blue-l:    #EAF4FB;
  --blue:      #457B9D;
  --warn:      #F4A261;
  --warn-l:    #FEF3E9;
  --danger:    #E63946;
  --danger-l:  #FDECEA;
  --ok:        #2A9D8F;
  --ok-l:      #E8F7F5;
  --border:    #D9E8E6;
  --bg:        #F4F9F8;
  --text:      #1A2E2C;
  --muted:     #607D7B;
}

/* ── Page background ── */
.main { background: var(--bg); }
.block-container { padding: 1.5rem 2rem 2rem 2rem; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
  background: #FFFFFF;
  border-left: 2px solid var(--border);
  direction: rtl;
}
[data-testid="stSidebar"] * { direction: rtl; text-align: right; }
[data-testid="stSidebarNav"] { direction: rtl; }

/* ── Hide default Streamlit decorations ── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

/* ── Typography ── */
h1 { color: var(--accent); font-size: 2rem; font-weight: 700; }
h2 { color: var(--accent); font-size: 1.5rem; font-weight: 600; }
h3 { color: var(--accent); font-size: 1.15rem; font-weight: 600; }
p, li, label { color: var(--text); line-height: 1.7; }

/* ── Card helper ── */
.card {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.25rem 1.5rem;
  margin-bottom: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.card-blue  { background: var(--blue-l);   border-color: #B8D8EC; }
.card-green { background: var(--primary-l); border-color: #A8DDD8; }
.card-warn  { background: var(--warn-l);   border-color: #F9C89A; }
.card-danger{ background: var(--danger-l); border-color: #F5B2B6; }

/* ── Badges ── */
.badge {
  display: inline-block;
  padding: 3px 12px;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 600;
  margin: 2px;
}
.badge-ok     { background: var(--ok-l);     color: #1A7A6F; border:1px solid #9ECFC9; }
.badge-warn   { background: var(--warn-l);   color: #A0522D; border:1px solid #F2B97F; }
.badge-danger { background: var(--danger-l); color: #9B1C24; border:1px solid #EFA0A5; }

/* ── Tables ── */
.stDataFrame, table { direction: rtl; text-align: right; }
th { text-align: right !important; color: var(--accent); }
td { text-align: right !important; }

/* ── Forms ── */
.stTextInput input, .stTextArea textarea, .stSelectbox select {
  direction: rtl; text-align: right;
  border-radius: 8px; border: 1px solid var(--border);
}
.stRadio label, .stCheckbox label { direction: rtl; text-align: right; }
.stRadio > div { direction: rtl; }

/* ── Buttons ── */
.stButton > button {
  background: var(--primary); color: white; border: none;
  border-radius: 8px; padding: 0.45rem 1.4rem;
  font-weight: 600; font-size: 0.95rem;
  transition: background 0.2s;
}
.stButton > button:hover { background: #238276; }

/* ── Metric boxes ── */
[data-testid="metric-container"] {
  background: white; border: 1px solid var(--border);
  border-radius: 12px; padding: 0.8rem 1rem;
  direction: rtl;
}
[data-testid="metric-container"] label { text-align: right; }

/* ── Expanders ── */
.streamlit-expanderHeader {
  direction: rtl; text-align: right;
  background: #F0F8F7; border-radius: 8px;
  font-weight: 600; color: var(--accent);
}

/* ── Tabs ── */
.stTabs [role="tablist"] { direction: rtl; }
.stTabs [role="tab"] { color: var(--muted); font-weight: 500; }
.stTabs [role="tab"][aria-selected="true"] {
  color: var(--primary); border-bottom: 2px solid var(--primary);
}

/* ── Select ── */
.stSelectbox > div > div { direction: rtl; text-align: right; }

/* ── Alerts ── */
.stAlert { direction: rtl; text-align: right; }

/* ── Workflow arrow ── */
.workflow-step {
  background: white; border: 1.5px solid var(--border);
  border-radius: 12px; padding: 1rem 1.25rem;
  text-align: center; direction: rtl;
  box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}
.workflow-arrow {
  text-align: center; font-size: 1.6rem; color: var(--primary);
  margin: 0.2rem 0; direction: rtl;
}
.nav-logo {
  font-size: 1.6rem; font-weight: 700; color: var(--primary);
  margin-bottom: 0.5rem; text-align: right; direction: rtl;
}
.nav-tagline {
  font-size: 0.8rem; color: var(--muted);
  text-align: right; direction: rtl;
}
.section-divider {
  border: none; border-top: 2px solid var(--border); margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# DATA
# ═══════════════════════════════════════════════════════════════════════════════

PATIENTS = [
    {
        "id": 1,
        "name": "מיכל כהן",
        "age": 42, "sex": "נקבה",
        "context": "בדיקת שגרה שנתית",
        "labs": {
            "WBC": {"val": 6.2,  "unit": "×10³/µL", "ref": "4.5–11.0",  "status": "ok"},
            "Hemoglobin": {"val": 13.1, "unit": "g/dL",   "ref": "12.0–16.0","status": "ok"},
            "Ferritin":   {"val": 28,   "unit": "ng/mL",  "ref": "12–150",   "status": "ok"},
            "HbA1c":      {"val": 5.3,  "unit": "%",      "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 108,  "unit": "mg/dL",  "ref": "<100",     "status": "warn"},
            "HDL":        {"val": 62,   "unit": "mg/dL",  "ref": ">50",      "status": "ok"},
            "Triglycerides":{"val": 88, "unit": "mg/dL",  "ref": "<150",     "status": "ok"},
        },
        "summary": "ממצאים כמעט תקינים לחלוטין. ערך LDL גבולי-קל שכדאי לעקוב אחריו.",
        "findings": ["LDL"],
        "detail": {
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע' הנישא בדם ועלול להצטבר בדפנות כלי הדם לאורך זמן. הוא נמדד כחלק מפרופיל שומנים.",
                "why": "ערך של 108 mg/dL נחשב גבולי-נמוך. גורמים אפשריים: תזונה עתירת שומן רווי, נטייה גנטית, ירידה בפעילות גופנית, גיל ומין.",
                "urgency": "לרוב לא דחוף, אך כדאי לעקוב. מומלץ לדון עם רופא המשפחה בביקור הקרוב.",
                "contact": "רופא/ת משפחה בביקור השגרתי הבא. במידה והערך ימשיך לעלות, ייתכן שיידרש מעקב קרדיולוגי.",
                "questions": [
                    "מהו יעד ה-LDL המתאים עבורי לאור גורמי הסיכון האישיים שלי?",
                    "האם כדאי לחזור על פרופיל שומנים מלא בעוד שישה חודשים?",
                    "אילו שינויים תזונתיים עשויים להשפיע על הערך?",
                    "האם ה-HDL התקין שלי מאזן את הסיכון?",
                ]
            }
        }
    },
    {
        "id": 2,
        "name": "דוד לוי",
        "age": 58, "sex": "זכר",
        "context": "מעקב כולסטרול",
        "labs": {
            "WBC":        {"val": 7.1,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 14.8, "unit": "g/dL",  "ref": "13.5–17.5","status": "ok"},
            "Ferritin":   {"val": 95,   "unit": "ng/mL", "ref": "20–300",   "status": "ok"},
            "HbA1c":      {"val": 5.6,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 148,  "unit": "mg/dL", "ref": "<100",     "status": "danger"},
            "HDL":        {"val": 38,   "unit": "mg/dL", "ref": ">40",      "status": "warn"},
            "Triglycerides":{"val":195, "unit": "mg/dL", "ref": "<150",     "status": "warn"},
        },
        "summary": "פרופיל שומנים חריג: LDL מוגבה, HDL נמוך וטריגליצרידים גבוליים. מצריך דיון עם הרופא.",
        "findings": ["LDL", "HDL", "Triglycerides"],
        "detail": {
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע' שעלול להצטבר בכלי הדם. ערכים גבוהים לאורך זמן מגבירים את הסיכון לאירועים לבביים וכלי-דמיים.",
                "why": "ערך של 148 mg/dL גבוה מהיעד. גורמים אפשריים: תזונה, נטייה גנטית, משקל גוף, פעילות גופנית לא מספקת.",
                "urgency": "מומלץ לדון עם רופא המשפחה. הרופא יעריך את הסיכון הכולל ויחליט על הצעד הבא.",
                "contact": "רופא/ת משפחה. לאחר הערכה, ייתכן שהרופא יפנה לקרדיולוג אם יש גורמי סיכון נוספים.",
                "questions": [
                    "מהו יעד ה-LDL שלי לפי גיל וגורמי הסיכון האישיים?",
                    "האם השילוב של LDL גבוה, HDL נמוך וטריגליצרידים מוגברים מחייב בדיקות לב נוספות?",
                    "האם שינוי תזונתי ופעילות גופנית עשויים להספיק בשלב זה?",
                    "מתי כדאי לחזור על פרופיל שומנים מלא?",
                ]
            },
            "HDL": {
                "what": "HDL הוא הכולסטרול ה'טוב' המסייע לפנות כולסטרול עודף מכלי הדם. ערכים נמוכים מגבירים את הסיכון הקרדיו-וסקולרי.",
                "why": "ערך של 38 mg/dL נמוך מהרצוי. גורמים: פעילות גופנית לא מספקת, עישון, השמנה, תזונה עתירת פחמימות פשוטות.",
                "urgency": "לרוב לא דחוף לבדידות, אך בשילוב עם LDL גבוה כדאי לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "מה ניתן לעשות כדי להעלות את רמת ה-HDL?",
                    "האם פעילות גופנית אירובית קבועה תשפיע על הערך?",
                ]
            },
            "Triglycerides": {
                "what": "טריגליצרידים הם שומנים בדם המגיעים בעיקר ממזון ומסוכר. ערכים גבוהים לאורך זמן קשורים לסיכון מטבולי.",
                "why": "ערך של 195 mg/dL גבולי-גבוה. גורמים: תזונה עתירת סוכר ופחמימות, אלכוהול, השמנה.",
                "urgency": "מומלץ לדון עם רופא המשפחה בשילוב עם שאר ממצאי פרופיל השומנים.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "האם שינוי תזונתי יכול להוריד את הטריגליצרידים?",
                    "מתי כדאי לחזור על הבדיקה?",
                ]
            }
        }
    },
    {
        "id": 3,
        "name": "שרה אברהם",
        "age": 35, "sex": "נקבה",
        "context": "עייפות, תזונה צמחונית",
        "labs": {
            "WBC":        {"val": 5.8,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 11.4, "unit": "g/dL",  "ref": "12.0–16.0","status": "danger"},
            "Ferritin":   {"val": 7,    "unit": "ng/mL", "ref": "12–150",   "status": "danger"},
            "HbA1c":      {"val": 5.1,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 82,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
        },
        "summary": "דפוס עקבי של מחסור בברזל: פריטין נמוך ברור והמוגלובין מתחת לנורמה. עייפות היא תסמין שכיח. כדאי לדון עם הרופא.",
        "findings": ["Hemoglobin", "Ferritin"],
        "detail": {
            "Ferritin": {
                "what": "פריטין הוא חלבון שמאחסן ברזל בגוף. הערך משקף את מאגרי הברזל הכוללים, ולעיתים יורד עוד לפני שמופיע שינוי משמעותי בהמוגלובין.",
                "why": "ערך של 7 ng/mL נמוך ברור. גורמים אפשריים: תזונה צמחונית עם ספיגת ברזל מוגבלת, מחזור חודשי, צריכת ויטמין C נמוכה המפחיתה ספיגת ברזל.",
                "urgency": "מומלץ לדון עם רופא המשפחה. הרופא יחליט אם נדרשות בדיקות נוספות או טיפול.",
                "contact": "רופא/ת משפחה. אם הממצא יישאר נמוך לאחר טיפול, הרופא יוכל להפנות להמטולוג.",
                "questions": [
                    "האם התזונה הצמחונית יכולה להסביר את רמת הפריטין הנמוכה?",
                    "האם כדאי לבדוק גם ברזל בסרום, טרנספרין וסטורציית טרנספרין?",
                    "האם יש צורך בתוסף ברזל, ואם כן, באיזה מינון?",
                    "מתי כדאי לחזור על הבדיקה לאחר התחלת טיפול?",
                ]
            },
            "Hemoglobin": {
                "what": "המוגלובין הוא החלבון שנושא חמצן בתאי הדם האדומים. ערכים נמוכים מצביעים על אנמיה, אך הסיבה דורשת הערכה רפואית.",
                "why": "ערך של 11.4 g/dL נמוך מהטווח. בשילוב עם פריטין נמוך, ייתכן ומדובר בדפוס של חסר ברזל.",
                "urgency": "מומלץ לדון עם רופא המשפחה. עייפות בשילוב עם ממצאים אלה מצדיקה הערכה רפואית.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "האם דפוס הבדיקות יכול להתאים לחסר ברזל?",
                    "האם כדאי לבדוק גורמים אפשריים לאיבוד דם או ספיגה נמוכה?",
                    "האם יש צורך בבדיקות נוספות כמו B12 או חומצה פולית?",
                    "מהו לוח הזמנים המתאים למעקב?",
                ]
            }
        }
    },
    {
        "id": 4,
        "name": "יוסף מזרחי",
        "age": 52, "sex": "זכר",
        "context": "מעקב סוכר",
        "labs": {
            "WBC":        {"val": 6.8,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 15.2, "unit": "g/dL",  "ref": "13.5–17.5","status": "ok"},
            "Ferritin":   {"val": 110,  "unit": "ng/mL", "ref": "20–300",   "status": "ok"},
            "HbA1c":      {"val": 6.8,  "unit": "%",     "ref": "<5.7",     "status": "danger"},
            "LDL":        {"val": 122,  "unit": "mg/dL", "ref": "<100",     "status": "warn"},
        },
        "summary": "HbA1c חריג המצריך דיון עם הרופא. LDL גבולי בנוסף. בדיקות אלה לבדן אינן מאבחנות. חשוב להגיע לרופא.",
        "findings": ["HbA1c", "LDL"],
        "detail": {
            "HbA1c": {
                "what": "HbA1c משקף את רמות הסוכר הממוצעות בדם לאורך כשלושה חודשים. זהו מדד מצטבר ולא מדידה חד-פעמית, ולכן הוא מועיל להבנת מגמות.",
                "why": "ערך של 6.8% גבוה מהרצוי. גורמים אפשריים: תזונה, פעילות גופנית, משקל גוף, גנטיקה, רמות מתח. הרופא יבחן את התמונה הכוללת.",
                "urgency": "מומלץ לדון עם רופא המשפחה בהקדם האפשרי.",
                "contact": "רופא/ת משפחה. הרופא יוכל להחליט האם יש צורך בהפניה לאנדוקרינולוג.",
                "questions": [
                    "האם הערך השתנה לעומת בדיקות קודמות?",
                    "מה מומלץ לשנות בתזונה ובאורח החיים בשלב זה?",
                    "האם נדרשות בדיקות נוספות?",
                    "מה לוח הזמנים למעקב?",
                ]
            },
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע'. ערכים גבוהים לאורך זמן קשורים לסיכון לב-כלי-דם.",
                "why": "ערך של 122 mg/dL גבולי. בשילוב עם ממצאי הסוכר, חשוב לדון על הפרופיל הקרדיו-מטבולי הכולל.",
                "urgency": "מומלץ לדון עם רופא המשפחה.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "מהו יעד ה-LDL שלי לאור שאר הממצאים?",
                    "האם שינוי אורח חיים יכול לשפר גם את הסוכר וגם את הכולסטרול?",
                ]
            }
        }
    },
    {
        "id": 5,
        "name": "נועה גרין",
        "age": 28, "sex": "נקבה",
        "context": "מחלה ויראלית לאחרונה",
        "labs": {
            "WBC":        {"val": 11.8, "unit": "×10³/µL","ref": "4.5–11.0","status": "warn"},
            "Hemoglobin": {"val": 12.8, "unit": "g/dL",  "ref": "12.0–16.0","status": "ok"},
            "Ferritin":   {"val": 45,   "unit": "ng/mL", "ref": "12–150",   "status": "ok"},
            "HbA1c":      {"val": 5.0,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 75,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
        },
        "summary": "WBC גבולי-גבוה, אך בהקשר של מחלה ויראלית אחרונה זהו ממצא שכיח. כדאי לדון עם הרופא.",
        "findings": ["WBC"],
        "detail": {
            "WBC": {
                "what": "בדיקת WBC מודדת את מספר תאי הדם הלבנים בדם. תאים אלו הם חלק ממערכת החיסון ועוזרים לגוף להגיב לזיהומים, דלקות ומצבים נוספים.",
                "why": "ערך של 11.8 גבולי-גבוה. לאחר מחלה ויראלית, עלייה קלה ב-WBC היא תגובה שכיחה ולרוב חולפת. גורמים אחרים: מתח, תרופות, זיהום חיידקי.",
                "urgency": "לרוב לא דחוף בהקשר זה, אך כדאי לעדכן את הרופא ולשקול חזרה על הבדיקה.",
                "contact": "רופא/ת משפחה בביקור הקרוב.",
                "questions": [
                    "האם העלייה ב-WBC יכולה להתאים למחלה שהייתה לי לאחרונה?",
                    "האם כדאי להשוות לבדיקות קודמות שלי?",
                    "האם יש צורך לחזור על ספירת הדם בעוד מספר שבועות?",
                    "האם CRP יכול לעזור להשלים את התמונה?",
                ]
            }
        }
    },
    {
        "id": 6,
        "name": "אלי פרץ",
        "age": 45, "sex": "זכר",
        "context": "עייפות, ללא תסמינים נוספים",
        "labs": {
            "WBC":        {"val": 13.5, "unit": "×10³/µL","ref": "4.5–11.0","status": "danger"},
            "Hemoglobin": {"val": 14.1, "unit": "g/dL",  "ref": "13.5–17.5","status": "ok"},
            "Ferritin":   {"val": 60,   "unit": "ng/mL", "ref": "20–300",   "status": "ok"},
            "HbA1c":      {"val": 5.4,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 95,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
            "CRP":        {"val": 18,   "unit": "mg/L",  "ref": "<5",       "status": "danger"},
        },
        "summary": "WBC מוגבה בשילוב עם CRP גבוה — ממצאים שמצביעים על תגובה דלקתית. מומלץ לפנות לרופא.",
        "findings": ["WBC", "CRP"],
        "detail": {
            "WBC": {
                "what": "תאי הדם הלבנים הם חלק ממערכת החיסון. עלייה ניכרת עלולה להצביע על זיהום, דלקת או מצבים אחרים הדורשים הערכה.",
                "why": "ערך של 13.5 גבוה מהטווח. בשילוב עם CRP גבוה, ייתכן ומדובר בתגובה לזיהום או דלקת. הרופא יעריך.",
                "urgency": "מומלץ לפנות לרופא המשפחה בקרוב.",
                "contact": "רופא/ת משפחה. הרופא יחליט אם נדרשות בדיקות נוספות.",
                "questions": [
                    "האם השילוב של WBC ו-CRP מצריך בירור נוסף?",
                    "האם יש תסמינים נוספים שכדאי לשים לב אליהם?",
                    "מתי כדאי לחזור על הבדיקות?",
                    "האם נדרשות בדיקות תרבית או בדיקות נוספות?",
                ]
            },
            "CRP": {
                "what": "CRP הוא חלבון המופק בכבד כתגובה לדלקת. עלייה בערכו מצביעה על תגובה חיסונית פעילה בגוף.",
                "why": "ערך של 18 mg/L גבוה. גורמים אפשריים: זיהום חיידקי, דלקת, מחלה אוטואימונית. הרופא יעריך את הגורם.",
                "urgency": "מומלץ לדון עם רופא המשפחה בקרוב.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "מה יכול להסביר את ה-CRP הגבוה?",
                    "האם כדאי לחזור על הבדיקה לאחר מספר שבועות?",
                ]
            }
        }
    },
    {
        "id": 7,
        "name": "רחל שמעון",
        "age": 63, "sex": "נקבה",
        "context": "מעקב סוכר",
        "labs": {
            "WBC":        {"val": 7.2,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 12.5, "unit": "g/dL",  "ref": "12.0–16.0","status": "ok"},
            "Ferritin":   {"val": 32,   "unit": "ng/mL", "ref": "12–150",   "status": "ok"},
            "HbA1c":      {"val": 6.2,  "unit": "%",     "ref": "<5.7",     "status": "warn"},
            "LDL":        {"val": 105,  "unit": "mg/dL", "ref": "<100",     "status": "warn"},
        },
        "summary": "HbA1c גבולי — דורש מעקב. LDL גבולי-קל. מומלץ לדון עם הרופא על שינויי אורח חיים.",
        "findings": ["HbA1c", "LDL"],
        "detail": {
            "HbA1c": {
                "what": "HbA1c משקף את רמות הסוכר הממוצעות בדם לאורך כשלושה חודשים — מדד מצטבר המשקף מגמה ולא מדידה חד-פעמית.",
                "why": "ערך של 6.2% גבולי. גורמים: תזונה, פעילות גופנית, משקל, גנטיקה. חשוב להשוות לבדיקות קודמות.",
                "urgency": "מומלץ לדון עם רופא המשפחה.",
                "contact": "רופא/ת משפחה. הרופא יחליט האם נדרסת הפניה לאנדוקרינולוג.",
                "questions": [
                    "האם הערך עלה לעומת בדיקות קודמות?",
                    "אילו שינויים באורח החיים עשויים להשפיע?",
                    "מה לוח הזמנים המתאים לבדיקת מעקב?",
                    "האם יש גורמי סיכון נוספים שכדאי לקחת בחשבון?",
                ]
            },
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע'. ערכים גבוהים לאורך זמן מגבירים את הסיכון הקרדיו-וסקולרי.",
                "why": "ערך של 105 גבולי. בשילוב עם ממצאי HbA1c, חשוב לבחון את הפרופיל המטבולי הכולל.",
                "urgency": "לרוב לא דחוף לבדידות, אך כדאי לדון בשילוב עם HbA1c.",
                "contact": "רופא/ת משפחה.",
                "questions": [
                    "מהו יעד ה-LDL שלי לאור גילי וממצאי הסוכר?",
                    "האם שינוי תזונתי יכול לשפר גם את הכולסטרול וגם את הסוכר?",
                ]
            }
        }
    },
    {
        "id": 8,
        "name": "אמיר בן-דוד",
        "age": 31, "sex": "זכר",
        "context": "ללא תסמינים, בדיקת שגרה",
        "labs": {
            "WBC":        {"val": 5.5,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 15.5, "unit": "g/dL",  "ref": "13.5–17.5","status": "ok"},
            "Ferritin":   {"val": 88,   "unit": "ng/mL", "ref": "20–300",   "status": "ok"},
            "HbA1c":      {"val": 5.2,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 78,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
            "HDL":        {"val": 58,   "unit": "mg/dL", "ref": ">40",      "status": "ok"},
        },
        "summary": "כל הממצאים בטווח התקין. אין צורך בפעולה מיידית.",
        "findings": [],
        "detail": {}
    },
    {
        "id": 9,
        "name": "טל בן-חיים",
        "age": 24, "sex": "נקבה",
        "context": "עייפות, תזונה טבעונית",
        "labs": {
            "WBC":        {"val": 4.9,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 12.2, "unit": "g/dL",  "ref": "12.0–16.0","status": "ok"},
            "Ferritin":   {"val": 14,   "unit": "ng/mL", "ref": "12–150",   "status": "warn"},
            "HbA1c":      {"val": 4.9,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 70,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
        },
        "summary": "פריטין גבולי-נמוך, אופייני לתזונה טבעונית. כדאי לעקוב ולדון עם הרופא על תוסף ברזל.",
        "findings": ["Ferritin"],
        "detail": {
            "Ferritin": {
                "what": "פריטין הוא חלבון שמאחסן ברזל בגוף. ערך גבולי-נמוך עלול להקדים ירידה בהמוגלובין.",
                "why": "ערך של 14 גבולי. תזונה טבעונית נוטה להכיל ברזל שאינו ממקור בשר, הנספג פחות ביעילות.",
                "urgency": "לרוב לא דחוף, אך כדאי לעקוב ולדון עם הרופא.",
                "contact": "רופא/ת משפחה. ייתכן שניתן יהיה להתייעץ גם עם דיאטן/ית.",
                "questions": [
                    "האם התזונה הטבעונית שלי יכולה להסביר את הפריטין הגבולי?",
                    "האם כדאי להוסיף תוסף ברזל, ואם כן, מתי ובאיזה מינון?",
                    "כמה לעתים קרובות כדאי לחזור על הבדיקה?",
                    "האם כדאי לבדוק B12 בנוסף?",
                ]
            }
        }
    },
    {
        "id": 10,
        "name": "משה כץ",
        "age": 68, "sex": "זכר",
        "context": "מעקב שגרתי, מחלת לב ידועה",
        "labs": {
            "WBC":        {"val": 8.1,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 13.2, "unit": "g/dL",  "ref": "13.5–17.5","status": "warn"},
            "Ferritin":   {"val": 42,   "unit": "ng/mL", "ref": "20–300",   "status": "ok"},
            "HbA1c":      {"val": 5.8,  "unit": "%",     "ref": "<5.7",     "status": "warn"},
            "LDL":        {"val": 88,   "unit": "mg/dL", "ref": "<70",      "status": "warn"},
        },
        "summary": "מטופל עם מחלת לב — יעד LDL מחמיר יותר מהנורמה הרגילה. HbA1c גבולי והמוגלובין גבולי-נמוך. מומלץ לדון עם הרופא.",
        "findings": ["LDL", "HbA1c", "Hemoglobin"],
        "detail": {
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע'. בחולי לב, הגורם הסיכון גבוה יותר ולכן היעד מחמיר יותר — לרוב מתחת ל-70.",
                "why": "ערך של 88 גבוה מהיעד למטופל עם מחלת לב, גם אם נמוך מהיעד הכללי. הרופא יעריך את הצורך בהתאמת טיפול.",
                "urgency": "מומלץ לדון עם רופא המשפחה או הקרדיולוג.",
                "contact": "רופא/ת משפחה ו/או קרדיולוג/ית.",
                "questions": [
                    "מהו יעד ה-LDL שלי לאור מחלת הלב?",
                    "האם הטיפול הנוכחי מספיק להשגת היעד?",
                    "מתי כדאי לחזור על פרופיל שומנים?",
                ]
            },
            "HbA1c": {
                "what": "HbA1c משקף את רמות הסוכר הממוצעות בשלושה חודשים.",
                "why": "ערך של 5.8% גבולי. בחולי לב חשוב לעקוב מקרוב.",
                "urgency": "מומלץ לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["האם הערך עלה לעומת הפעם הקודמת?", "מה מומלץ לשנות?"]
            },
            "Hemoglobin": {
                "what": "המוגלובין נושא חמצן בדם. ערך גבולי-נמוך בגיל מבוגר עם מחלת לב עשוי לדרוש הערכה.",
                "why": "ערך של 13.2 גבולי-נמוך לגבר.",
                "urgency": "כדאי לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["האם הירידה בהמוגלובין רלוונטית לטיפול שאני מקבל?", "האם נדרשת בדיקת מעקב?"]
            }
        }
    },
    {
        "id": 11,
        "name": "לילי ישראלי",
        "age": 38, "sex": "נקבה",
        "context": "בדיקת שגרה, ללא תסמינים",
        "labs": {
            "WBC":        {"val": 6.0,  "unit": "×10³/µL","ref": "4.5–11.0","status": "ok"},
            "Hemoglobin": {"val": 13.8, "unit": "g/dL",  "ref": "12.0–16.0","status": "ok"},
            "Ferritin":   {"val": 55,   "unit": "ng/mL", "ref": "12–150",   "status": "ok"},
            "HbA1c":      {"val": 5.5,  "unit": "%",     "ref": "<5.7",     "status": "ok"},
            "LDL":        {"val": 88,   "unit": "mg/dL", "ref": "<100",     "status": "ok"},
            "HDL":        {"val": 71,   "unit": "mg/dL", "ref": ">50",      "status": "ok"},
            "Triglycerides":{"val":95,  "unit": "mg/dL", "ref": "<150",     "status": "ok"},
        },
        "summary": "כל הממצאים בטווח התקין. פרופיל מצוין לגיל.",
        "findings": [],
        "detail": {}
    },
    {
        "id": 12,
        "name": "גיא שפירא",
        "age": 48, "sex": "זכר",
        "context": "ממצאים מעורבים גבוליים",
        "labs": {
            "WBC":        {"val": 10.2, "unit": "×10³/µL","ref": "4.5–11.0","status": "warn"},
            "Hemoglobin": {"val": 14.0, "unit": "g/dL",  "ref": "13.5–17.5","status": "ok"},
            "Ferritin":   {"val": 18,   "unit": "ng/mL", "ref": "20–300",   "status": "warn"},
            "HbA1c":      {"val": 6.0,  "unit": "%",     "ref": "<5.7",     "status": "warn"},
            "LDL":        {"val": 118,  "unit": "mg/dL", "ref": "<100",     "status": "warn"},
            "CRP":        {"val": 6.5,  "unit": "mg/L",  "ref": "<5",       "status": "warn"},
        },
        "summary": "מספר ממצאים גבוליים בו-זמנית — WBC, פריטין, HbA1c, LDL ו-CRP. חשוב לדון עם הרופא על התמונה הכוללת.",
        "findings": ["WBC", "Ferritin", "HbA1c", "LDL", "CRP"],
        "detail": {
            "WBC": {
                "what": "תאי הדם הלבנים הם חלק ממערכת החיסון.",
                "why": "ערך של 10.2 גבולי. עלול להיות קשור לדלקת קלה שהחלה בשאר הממצאים.",
                "urgency": "כדאי לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["האם ה-WBC הגבולי קשור לשאר הממצאים?", "מתי כדאי לחזור על הבדיקות?"]
            },
            "Ferritin": {
                "what": "פריטין משקף את מאגרי הברזל בגוף.",
                "why": "ערך של 18 גבולי-נמוך.",
                "urgency": "כדאי לעקוב.",
                "contact": "רופא/ת משפחה.",
                "questions": ["האם הפריטין הנמוך קשור לתזונה?", "האם נדרש מעקב?"]
            },
            "HbA1c": {
                "what": "HbA1c משקף רמות סוכר ממוצעות.",
                "why": "ערך של 6.0% גבולי.",
                "urgency": "כדאי לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["מה מומלץ לשנות באורח החיים?", "מה לוח הזמנים לבדיקת מעקב?"]
            },
            "LDL": {
                "what": "LDL הוא הכולסטרול ה'רע'.",
                "why": "ערך של 118 גבולי.",
                "urgency": "מומלץ לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["מהו יעד ה-LDL שלי?", "האם שינוי תזונתי מספיק?"]
            },
            "CRP": {
                "what": "CRP הוא סמן דלקתי.",
                "why": "ערך של 6.5 גבולי-גבוה מעט.",
                "urgency": "כדאי לדון עם הרופא.",
                "contact": "רופא/ת משפחה.",
                "questions": ["מה יכול להסביר את ה-CRP הגבולי?", "האם כדאי לחזור על הבדיקה?"]
            }
        }
    },
]

LAB_NAMES_HE = {
    "WBC": "תאי דם לבנים (WBC)",
    "Hemoglobin": "המוגלובין",
    "Ferritin": "פריטין",
    "HbA1c": "המוגלובין מסוכרר (HbA1c)",
    "LDL": "כולסטרול LDL",
    "HDL": "כולסטרול HDL",
    "Triglycerides": "טריגליצרידים",
    "CRP": "חלבון CRP",
}

STATUS_BADGE = {
    "ok":     ('<span class="badge badge-ok">🟢 תקין</span>', "🟢"),
    "warn":   ('<span class="badge badge-warn">🟡 גבולי</span>', "🟡"),
    "danger": ('<span class="badge badge-danger">🔴 חריג</span>', "🔴"),
}

PAGES = [
    "🏠  עמוד הבית",
    "📊  לוח מטופל",
    "⚙️  כיצד זה עובד",
    "🤔  למה לא ChatGPT?",
    "🛡️  בטיחות ואתיקה",
    "💬  משוב מהמטופל",
]

# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="nav-logo">🩺 MedExplain AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="nav-tagline">מערכת AI להסבר תוצאות בדיקות דם</div>', unsafe_allow_html=True)
    st.markdown("---")
    selected_page = st.radio("ניווט", PAGES, label_visibility="collapsed")
    st.markdown("---")
    st.markdown("""
<div style="font-size:0.78rem; color:var(--muted); direction:rtl; text-align:right; line-height:1.6;">
🎓 פרויקט קורס Medical AI<br>
📋 נתונים סינתטיים בלבד<br>
❌ אינו כלי אבחון רפואי
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1: HOME
# ═══════════════════════════════════════════════════════════════════════════════
if selected_page == PAGES[0]:
    st.markdown("# 🩺 MedExplain AI")
    st.markdown("### מערכת AI להסבר תוצאות בדיקות דם")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Problem statement
    st.markdown("""
<div class="card card-blue">
<h3>🎯 הבעיה שאנחנו פותרים</h3>
<p>מיליוני ישראלים מקבלים כל שנה תוצאות בדיקות דם דרך אפליקציית קופת החולים.
רבים מהם נתקלים בערכים חריגים או גבוליים — ולא יודעים מה לחשוב.
הם מחפשים מידע בגוגל, מגיעים לרופא חרדים, או לחלופין — מתעלמים לחלוטין.</p>
</div>
""", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
<div class="card" style="text-align:center; direction:rtl;">
<div style="font-size:2.2rem;">😟</div>
<h3>חרדה מיותרת</h3>
<p style="font-size:0.9rem;">ממצאים גבוליים שכיחים מתפרשים כמסוכנים ללא הקשר מתאים</p>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
<div class="card" style="text-align:center; direction:rtl;">
<div style="font-size:2.2rem;">🔍</div>
<h3>חיפוש בגוגל</h3>
<p style="font-size:0.9rem;">מידע כללי לא מותאם להקשר הרפואי האישי של המטופל</p>
</div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
<div class="card" style="text-align:center; direction:rtl;">
<div style="font-size:2.2rem;">🩺</div>
<h3>ביקור לא מוכן</h3>
<p style="font-size:0.9rem;">המטופל מגיע לרופא ללא שאלות ממוקדות ומבוזבז זמן יקר</p>
</div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("## 💡 הפתרון שלנו")

    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""
<div class="card card-green">
<h3>✅ מה המערכת עושה</h3>
<ul>
<li>מסבירה בעברית פשוטה את משמעות ממצאי הבדיקה</li>
<li>מציגה הקשר קליני מותאם לפרופיל המטופל</li>
<li>מייצרת שאלות מוכנות לדיון עם הרופא</li>
<li>מפחיתה חרדה מיותרת סביב ממצאים גבוליים נפוצים</li>
<li>מנחה את המטופל לפנות לגורם המתאים</li>
</ul>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
<div class="card card-warn">
<h3>❌ מה המערכת לא עושה</h3>
<ul>
<li>אינה מאבחנת מחלות</li>
<li>אינה ממליצה על טיפול תרופתי</li>
<li>אינה מחליפה את הרופא</li>
<li>אינה נותנת ודאות רפואית</li>
<li>אינה מתאימה למצבי חירום</li>
</ul>
</div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("## 🏥 איפה זה משתלב?")
    st.markdown("""
<div class="card">
<p>MedExplain AI מדמה <strong>שכבת AI</strong> שתשתלב ישירות באפליקציות קופות החולים הישראליות —
כגון כללית אונליין, מכבי שירותי בריאות, מאוחדת ולאומית.
המטופל מקבל הסבר מיד לאחר קבלת תוצאות הבדיקה — בלחיצת כפתור אחת, בתוך הסביבה המוכרת של האפליקציה.</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="card card-blue" style="border-right: 4px solid #457B9D;">
<h3>🎓 הערה אקדמית</h3>
<p>זהו פרויקט הוכחת-יכולת (Proof of Concept) שנבנה במסגרת קורס Medical AI.
<strong>כל הנתונים סינתטיים לחלוטין</strong> ואינם מייצגים מטופלים אמיתיים.
המערכת אינה מחוברת לאף מאגר נתונים רפואי.</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2: PATIENT DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_page == PAGES[1]:
    st.markdown("# 📊 לוח מטופל")
    st.markdown("בחר/י מטופל לצפייה בתוצאות ובהסבר המותאם אישית.")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    patient_options = {f"{p['name']} — {p['context']}": p for p in PATIENTS}
    selected_name = st.selectbox("🔍 בחר/י מטופל", list(patient_options.keys()))
    p = patient_options[selected_name]

    # ── Patient summary card ────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("שם המטופל/ת", p["name"])
    col2.metric("גיל", p["age"])
    col3.metric("מין", p["sex"])
    col4.metric("הקשר קליני", p["context"])

    # ── Context card ────────────────────────────────────────────────────────
    st.markdown(f"""
<div class="card card-blue">
<strong>📋 הקשר קליני:</strong> {p['context']}
</div>
""", unsafe_allow_html=True)

    # ── Lab results table ───────────────────────────────────────────────────
    st.markdown("### 🔬 תוצאות הבדיקה")

    rows = []
    for lab, data in p["labs"].items():
        badge_html, emoji = STATUS_BADGE[data["status"]]
        rows.append({
            "בדיקה": LAB_NAMES_HE.get(lab, lab),
            "תוצאה": f"{data['val']} {data['unit']}",
            "טווח תקין": data["ref"],
            "סטטוס": f"{emoji} {'תקין' if data['status']=='ok' else 'גבולי' if data['status']=='warn' else 'חריג'}",
        })

    df = pd.DataFrame(rows)
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "בדיקה": st.column_config.TextColumn("בדיקה", width="large"),
            "תוצאה": st.column_config.TextColumn("תוצאה"),
            "טווח תקין": st.column_config.TextColumn("טווח תקין"),
            "סטטוס": st.column_config.TextColumn("סטטוס"),
        }
    )

    # ── Summary ─────────────────────────────────────────────────────────────
    summary_color = "card-green" if not p["findings"] else "card-warn" if all(
        p["labs"].get(f, {}).get("status") != "danger" for f in p["findings"]
    ) else "card-danger"

    st.markdown(f"""
<div class="card {summary_color}">
<strong>📝 סיכום קצר:</strong> {p['summary']}
</div>
""", unsafe_allow_html=True)

    # ── Detailed explanations ────────────────────────────────────────────────
    if p["findings"]:
        st.markdown("---")
        st.markdown("### 📖 הסבר מפורט לממצאים")

        for finding in p["findings"]:
            detail = p["detail"].get(finding, {})
            if not detail:
                continue
            lab_name = LAB_NAMES_HE.get(finding, finding)
            status = p["labs"][finding]["status"]
            val = p["labs"][finding]["val"]
            unit = p["labs"][finding]["unit"]
            badge_html, _ = STATUS_BADGE[status]

            with st.expander(f"🔬 {lab_name} — {val} {unit}  {['🟢','🟡','🔴'][['ok','warn','danger'].index(status)]}"):
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📌 מה הבדיקה מודדת?",
                    "🤔 למה הערך שונה?",
                    "⏱️ כמה זה דחוף?",
                    "👨‍⚕️ למי לפנות?",
                    "❓ שאלות לרופא"
                ])
                with tab1:
                    st.markdown(f"<p>{detail.get('what','')}</p>", unsafe_allow_html=True)
                with tab2:
                    st.markdown(f"<p>{detail.get('why','')}</p>", unsafe_allow_html=True)
                with tab3:
                    urgency = detail.get('urgency','')
                    if "מומלץ לפנות" in urgency or "בהקדם" in urgency:
                        color = "card-warn"
                    elif "שקול" in urgency:
                        color = "card-warn"
                    else:
                        color = "card-green"
                    st.markdown(f'<div class="card {color}"><p>{urgency}</p></div>', unsafe_allow_html=True)
                with tab4:
                    st.markdown(f"""
<div class="card card-blue">
<p>{detail.get('contact','')}</p>
<p style="font-size:0.85rem; color:var(--muted);">
ברוב המקרים הצעד הראשון הוא פנייה לרופא/ת המשפחה,
שיוכל/תוכל להחליט האם נדרש בירור נוסף או הפניה לגורם מקצועי.
</p>
</div>""", unsafe_allow_html=True)
                with tab5:
                    questions = detail.get("questions", [])
                    if questions:
                        for q in questions:
                            st.markdown(f"""
<div class="card" style="margin-bottom:0.5rem; padding:0.75rem 1rem; border-right:3px solid var(--primary);">
<p style="margin:0;">❓ {q}</p>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
<div class="card card-green">
<h3>✅ כל הממצאים תקינים</h3>
<p>כל ערכי הבדיקה נמצאים בטווח התקין. אין ממצאים גבוליים או חריגים הדורשים הסבר נוסף.</p>
<p>ממשיכים לבדיקות שגרה כמתוכנן. מומלץ לשמור את התוצאות לצורך השוואה עתידית.</p>
</div>
""", unsafe_allow_html=True)

    # ── Recommended contact ─────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""
<div class="card card-blue">
<h3>📞 המשך מומלץ</h3>
<p>
ברוב המקרים הצעד הראשון הוא פנייה לרופא/ת המשפחה, שיוכל/תוכל להחליט האם נדרש בירור נוסף.
ניתן לתאם תור דרך אפליקציית קופת החולים.
</p>
<p style="font-size:0.85rem; color:var(--muted);">
⚠️ האמור לעיל הוא מידע כללי בלבד. הסבר זה אינו מחליף ייעוץ רפואי מקצועי.
</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3: HOW IT WORKS
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_page == PAGES[2]:
    st.markdown("# ⚙️ כיצד זה עובד")
    st.markdown("זרימת העבודה של MedExplain AI בתוך מערכת קופת החולים")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    steps = [
        ("🏥", "תוצאות הגיעו", "תוצאות המעבדה מתקבלות באפליקציית קופת החולים ומאוחסנות בתיק הרפואי הדיגיטלי"),
        ("📂", "נתונים מובנים", "הנתונים מגיעים כפורמט מובנה (HL7/FHIR) — לא כ-PDF ולא כטקסט חופשי"),
        ("🤖", "עיבוד AI", "שכבת ה-AI מנתחת את הערכים, משווה לטווחי הייחוס, ומייצרת הסבר בעברית פשוטה"),
        ("🛡️", "לוגיקת בטיחות", "מסנן בטיחות מונע ניסוחים אבחנתיים, טיפוליים או מאיימים"),
        ("📋", "שאלות לרופא", "המערכת מייצרת שאלות מותאמות-אישית לדיון עם הרופא"),
        ("👨‍⚕️", "הרופא מחליט", "הרופא נשאר הסמכות הקלינית הבלעדית. המערכת מסייעת — לא מחליפה"),
    ]

    for i, (icon, title, desc) in enumerate(steps):
        col1, col2, col3 = st.columns([1, 8, 1])
        with col2:
            st.markdown(f"""
<div class="workflow-step">
<div style="font-size:2.5rem; margin-bottom:0.3rem;">{icon}</div>
<h3 style="margin:0.2rem 0;">{title}</h3>
<p style="margin:0; font-size:0.9rem; color:var(--muted);">{desc}</p>
</div>""", unsafe_allow_html=True)
        if i < len(steps) - 1:
            with col2:
                st.markdown('<div class="workflow-arrow">⬇</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🔧 ארכיטקטורה טכנית (מושגית)")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
<div class="card">
<h3>📥 קלט</h3>
<ul style="font-size:0.9rem;">
<li>ערכי בדיקה מהתיק הרפואי</li>
<li>גיל, מין, הקשר קליני</li>
<li>היסטוריית בדיקות (אופציונלי)</li>
</ul>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
<div class="card card-blue">
<h3>⚙️ עיבוד</h3>
<ul style="font-size:0.9rem;">
<li>השוואה לטווחי ייחוס מותאמים</li>
<li>מנוע הסברים מבוסס-חוקים + LLM</li>
<li>מסנן בטיחות ועקביות</li>
</ul>
</div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
<div class="card">
<h3>📤 פלט</h3>
<ul style="font-size:0.9rem;">
<li>הסבר בעברית פשוטה</li>
<li>רמת דחיפות מוגדרת</li>
<li>שאלות לרופא</li>
</ul>
</div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 4: WHY NOT CHATGPT
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_page == PAGES[3]:
    st.markdown("# 🤔 למה לא ChatGPT רגיל?")
    st.markdown("השוואה בין צ'אטבוט ציבורי לבין שכבת AI משולבת בקופת חולים")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    comparison_data = {
        "קריטריון": [
            "פרטיות נתוני המטופל",
            "גישה לנתוני הבדיקה",
            "עקביות קלינית",
            "שפה ותרבות",
            "פיקוח רפואי",
            "סכנת אבחון שגוי",
            "שילוב בזרימת העבודה",
            "גבולות מוגדרים מראש",
            "אחריות מוסדית",
        ],
        "ChatGPT ציבורי 🤖": [
            "⚠️ נתונים נשלחים לשרת חיצוני",
            "❌ המטופל מדביק ידנית",
            "⚠️ תשובות משתנות בין שיחות",
            "⚠️ אנגלית, ללא הקשר ישראלי",
            "❌ אין פיקוח רפואי",
            "⚠️ עלול לנסח תשובות אבחנתיות",
            "❌ מחוץ לתהליך הרפואי",
            "❌ אין הגבלות מובנות",
            "❌ ללא אחריות מוסדית",
        ],
        "MedExplain AI (PoC) 🏥": [
            "✅ פועל בתוך מערכת הקופה",
            "✅ נתוני בדיקה ישירים מהתיק",
            "✅ הסברים מוגדרים ועקביים",
            "✅ עברית מותאמת תרבותית",
            "✅ הרופא נשאר הסמכות",
            "✅ מסנן בטיחות מובנה",
            "✅ חלק מהאפליקציה",
            "✅ גבולות קבועים מראש",
            "✅ אחריות מוסדית של הקופה",
        ],
    }

    df_comp = pd.DataFrame(comparison_data)
    st.dataframe(df_comp, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("""
<div class="card card-warn">
<h3>⚠️ חשוב לציין</h3>
<p>
אין הכוונה לטעון שמערכת זו מושלמת או נטולת סיכונים.
גם מערכת AI משולבת עלולה לטעות, לפשט יתר על המידה, או להחמיץ הקשרים קליניים חשובים.
<strong>הטענה היא שהשילוב המוסדי עשוי לשפר את הבטיחות ואת זרימת העבודה</strong> — לא שהוא פתרון שלם.
</p>
</div>
""", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
<div class="card card-green">
<h3>✅ יתרונות מרכזיים של הגישה המשולבת</h3>
<ul>
<li>גישה ישירה לנתוני בדיקה מובנים</li>
<li>ניסוחים עקביים שאושרו מראש</li>
<li>אין צורך שהמטופל יבין מה להעתיק</li>
<li>ממשק מוכר בתוך האפליקציה</li>
</ul>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
<div class="card card-warn">
<h3>⚠️ אתגרים שנותרו פתוחים</h3>
<ul>
<li>עדכון תכני הסברים עם שינויי קווים מנחים</li>
<li>הטיות אפשריות במאגר הלמידה</li>
<li>הצגת אמון יתר בתשובות AI</li>
<li>נגישות לאוכלוסיות עם קשיי קריאה</li>
</ul>
</div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 5: SAFETY & ETHICS
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_page == PAGES[4]:
    st.markdown("# 🛡️ בטיחות ואתיקה")
    st.markdown("עקרונות הבטיחות של MedExplain AI")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
<div class="card card-blue">
<h3>📚 עקרונות בסיסיים</h3>
<ul>
<li><strong>כלי חינוכי בלבד</strong> — לא כלי אבחון</li>
<li><strong>אין המלצת טיפול</strong> — הרופא מחליט</li>
<li><strong>נתונים סינתטיים</strong> — לצרכי PoC בלבד</li>
<li><strong>פיקוח אנושי</strong> — הרופא הוא הסמכות הסופית</li>
<li><strong>שקיפות</strong> — המטופל יודע שזהו כלי AI</li>
</ul>
</div>""", unsafe_allow_html=True)

        st.markdown("""
<div class="card card-green">
<h3>🔒 פרטיות ואבטחת מידע</h3>
<ul>
<li>פועל בתוך תשתית הקופה — לא שרת חיצוני</li>
<li>אין שמירת שיחות מחוץ לתיק</li>
<li>עומד בתקנות הגנת פרטיות ישראליות</li>
<li>אי-הכללה של מידע מזהה ב-prompts חיצוניים</li>
</ul>
</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
<div class="card card-warn">
<h3>⚠️ סיכונים מוכרים</h3>
<ul>
<li><strong>הזיות AI (Hallucinations)</strong> — המערכת עלולה לטעות</li>
<li><strong>הרגעת יתר</strong> — עלולה לא להדגיש ממצאים חשובים</li>
<li><strong>הטיה אפשרית</strong> — מחקר AI בריאות טרם מיצה את נושא ייצוגיות</li>
<li><strong>נגישות</strong> — לא מותאם עדיין לכלל האוכלוסיות</li>
<li><strong>תלות יתר</strong> — המטופל עשוי להסתמך עליה יתר על המידה</li>
</ul>
</div>""", unsafe_allow_html=True)

        st.markdown("""
<div class="card card-danger">
<h3>🚫 מה המערכת לעולם לא תאמר</h3>
<ul>
<li>"יש לך סוכרת"</li>
<li>"אתה חייב תרופה"</li>
<li>"אין צורך לפנות לרופא"</li>
<li>"הממצא מסוכן לחיים"</li>
<li>"יש לך אנמיה"</li>
<li>"הכל בסדר, לא צריך לדאוג"</li>
</ul>
</div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🧭 מסגרת אתית")

    eth_cols = st.columns(4)
    ethics = [
        ("⚖️", "הוגנות", "הסברים שוויוניים ומותאמים תרבותית"),
        ("👁️", "שקיפות", "המטופל יודע שמדובר ב-AI"),
        ("🤝", "אוטונומיה", "תמיכה בהחלטת המטופל, לא כפייה"),
        ("🎯", "מדידה", "מנגנוני משוב לשיפור מתמיד"),
    ]
    for col, (icon, title, desc) in zip(eth_cols, ethics):
        with col:
            st.markdown(f"""
<div class="card" style="text-align:center; direction:rtl;">
<div style="font-size:2rem;">{icon}</div>
<h3>{title}</h3>
<p style="font-size:0.85rem;">{desc}</p>
</div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
<div class="card card-blue">
<h3>📋 גילוי נאות</h3>
<p>
MedExplain AI הוא פרויקט הוכחת-יכולת שנבנה לצרכי קורס אקדמי בלבד.
הוא אינו מוצר רפואי מאושר, אינו עומד בתקני FDA/CE/AMAR, ואינו מיועד לשימוש קליני אמיתי.
כל הנתונים המוצגים הם סינתטיים לחלוטין.
</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 6: PATIENT FEEDBACK
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_page == PAGES[5]:
    st.markdown("# 💬 משוב מהמטופל")
    st.markdown("עזרי לנו לשפר את ההסברים")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    st.markdown("""
<div class="card card-blue">
<p>
המשוב שלך חשוב לנו לצרכי מחקר אקדמי בלבד.
<strong>אין שמירת מידע אישי מזהה.</strong>
זהו טופס דמו — נתוניך אינם נשמרים ואינם מועברים לאף גורם.
</p>
</div>
""", unsafe_allow_html=True)

    if "feedback_submitted" not in st.session_state:
        st.session_state.feedback_submitted = False

    if not st.session_state.feedback_submitted:
        with st.form("feedback_form"):
            st.markdown("### שאלות על ההסבר שקיבלת")

            q1 = st.radio(
                "עד כמה ההסבר היה ברור?",
                ["1 — לא ברור כלל", "2", "3 — ברור בינוני", "4", "5 — ברור מאוד"],
                horizontal=True
            )

            q2 = st.radio(
                "האם ההסבר עזר לך להבין את משמעות התוצאה?",
                ["1 — לא עזר", "2", "3 — עזר במידה מסוימת", "4", "5 — עזר מאוד"],
                horizontal=True
            )

            q3 = st.radio(
                "האם ברור לך יותר מה כדאי לשאול את הרופא?",
                ["כן", "חלקית", "לא"]
            )

            q4 = st.radio(
                "האם ההסבר הפחית את רמת החשש שלך?",
                ["כן מאוד", "במידה מסוימת", "לא", "לא רלוונטי"]
            )

            q5 = st.radio(
                "האם היית משתמש/ת בכלי כזה באפליקציית קופת החולים?",
                ["כן", "אולי", "לא"]
            )

            q6 = st.text_area(
                "מה עדיין לא היה ברור? (אופציונלי)",
                placeholder="ניתן לכתוב כאן הערות חופשיות...",
                height=100
            )

            submitted = st.form_submit_button("📤 שלח/י משוב")

            if submitted:
                st.session_state.feedback_submitted = True
                st.rerun()

    if st.session_state.feedback_submitted:
        st.markdown("""
<div class="card card-green">
<h3>✅ תודה על המשוב!</h3>
<p>
תודה על המשוב. בגרסה עתידית ניתן יהיה להשתמש במשובים מסוג זה כדי לשפר את בהירות ההסברים,
לזהות ניסוחים מבלבלים, ולוודא שהמערכת באמת מסייעת למטופלים להבין את תוצאות הבדיקות.
</p>
</div>
""", unsafe_allow_html=True)

        if st.button("🔄 שלח/י משוב נוסף"):
            st.session_state.feedback_submitted = False
            st.rerun()

    st.markdown("---")
    st.markdown("""
<div class="card card-blue">
<h3>🎓 הסבר אקדמי — מנגנון המשוב</h3>
<p>
מנגנון המשוב מאפשר להעריך את הצלחת המערכת מנקודת מבט של המטופל:
האם ההסבר היה ברור, האם הופחתה חרדה, והאם המטופל יודע טוב יותר מה לשאול את הרופא.
</p>
<p>
בגרסה עתידית, ניתוח אגרגטיבי של המשובים יאפשר:
</p>
<ul>
<li>זיהוי הסברים שאינם ברורים למטופלים</li>
<li>השוואת בהירות הסברים לפי סוג בדיקה</li>
<li>מדידת השפעה על חרדה לפי פרופיל מטופל</li>
<li>שיפור מתמיד של ניסוחי ה-AI</li>
</ul>
<p style="font-size:0.85rem; color:var(--muted);">
הערה: בפרויקט זה אין שמירת נתוני משוב אמיתית. כל המשוב הוא לצרכי הדגמה בלבד.
</p>
</div>
""", unsafe_allow_html=True)
