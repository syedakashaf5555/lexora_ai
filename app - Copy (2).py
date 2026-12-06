import streamlit as st
import requests
from fpdf import FPDF
from pathlib import Path
from html import escape
from datetime import date
import uuid

# =========================================================
# LEXORA AI | PAKISTAN LEGAL DOCUMENT PLATFORM
# =========================================================
st.set_page_config(
    page_title="Lexora AI | Pakistan Legal Documents",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PAGES = [
    "🏠 Home",
    "📄 Documents",
    "🤖 AI Assistant",
    "📚 Legal Information",
    "❓ FAQ",
    "ℹ️ About",
]

if "nav_page" not in st.session_state:
    st.session_state.nav_page = PAGES[0]

# =========================================================
# STYLING  (DARK THEME + WHITE TEXT)
# =========================================================
STYLE = """
<style>
:root {
  --bg:#0E1624; --surface:#162235; --surface2:#1B2A40;
  --line:#2D3F5A; --gold:#D4B062;
  --text:#F2F6FB; --muted:#B8C5D6;
  color-scheme: dark;
}
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
  background:#0E1624 !important;
  color:#F2F6FB !important;
}
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stAppDeployButton"],
#MainMenu {display:none !important;}
footer {visibility:hidden;}
.block-container {
  max-width:1220px;
  padding-top:1.6rem !important;
  padding-bottom:4rem;
}
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1,
.stApp h2, .stApp h3, .stApp h4 {
  font-family:Inter,"Segoe UI",Arial,sans-serif;
}
[data-testid="stIconMaterial"],
span[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined,
.material-icons {
  font-family:"Material Symbols Rounded","Material Symbols Outlined","Material Icons" !important;
  font-weight:400 !important;
  font-style:normal !important;
  letter-spacing:normal !important;
  text-transform:none !important;
  white-space:nowrap !important;
  -webkit-font-feature-settings:"liga" !important;
  font-feature-settings:"liga" !important;
}
.stApp p, .stApp li, .stApp label, .stApp span,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
  color:#F2F6FB;
}
h1,h2,h3,h4,h5,h6 {color:#FFFFFF !important; letter-spacing:-.02em;}
[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] *,
.stApp label {color:#FFFFFF !important; font-weight:650 !important;}
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {color:#B8C5D6 !important;}
hr {border-color:#2D3F5A !important;}
.hero {
 background:linear-gradient(120deg,#13233B 0%,#1D3858 70%,#274B70 100%);
 border:1px solid #D4B062; border-radius:22px;
 padding:45px 24px; text-align:center;
 box-shadow:0 16px 38px rgba(0,0,0,.35); margin:8px 0 26px;
}
.hero-kicker {color:#E8D3A0 !important;font-size:12px;font-weight:800;
 letter-spacing:.16em;text-transform:uppercase;margin-bottom:12px;}
.hero-title {color:#FFFFFF !important;font-size:clamp(34px,5vw,56px);
 font-weight:850;letter-spacing:-.04em;line-height:1.1;margin:0;}
.hero-sub {color:#F3E8CE !important;font-size:clamp(16px,2vw,21px);
 font-weight:650;margin-top:13px;}
.hero-copy {color:#DDE6F0 !important;font-size:15px;max-width:740px;
 margin:12px auto 0;line-height:1.75;}
.eyebrow {font-size:11px;font-weight:800;letter-spacing:.13em;
 text-transform:uppercase;color:#D4B062;margin:26px 0 5px;}
.section-heading {font-size:24px;font-weight:800;color:#FFFFFF;
 margin:4px 0 15px;padding-bottom:10px;border-bottom:1px solid #2D3F5A;}
.feature-card,.info-card {
 background:#162235 !important;border:1px solid #2D3F5A;border-radius:16px;
 padding:20px;box-shadow:0 6px 20px rgba(0,0,0,.25);height:100%;
 min-height:185px;
}
.info-card {min-height:0;border-left:4px solid #D4B062;margin:12px 0;}
.feature-icon {min-width:46px;width:fit-content;padding:0 12px;height:46px;border-radius:13px;
 background:#2A2415;border:1px solid #5A4A24;display:flex;align-items:center;
 justify-content:center;font-size:23px;margin-bottom:12px;color:#E8D3A0;font-weight:700;}
.feature-title {font-size:18px;font-weight:800;color:#FFFFFF !important;margin-bottom:7px;}
.feature-copy {font-size:14px;color:#C9D5E3 !important;line-height:1.65;}
.small-note {background:#2A2415;border:1px solid #5A4A24;border-radius:12px;
 padding:13px 16px;color:#F3E8CE !important;font-size:13px;line-height:1.65;margin-top:16px;}
.small-note b {color:#FFFFFF !important;}
.disclaimer {
 background:#2A2415;border:1px solid #5A4A24;border-left:4px solid #D4B062;
 border-radius:12px;padding:16px 18px;color:#F3E8CE !important;
 font-size:14px;line-height:1.7;margin:8px 0 18px;
}
.disclaimer b {color:#FFFFFF !important;}
div[role="radiogroup"] {gap:7px !important;flex-wrap:wrap !important;}
div[role="radiogroup"] label {
 background:#162235 !important;border:1px solid #2D3F5A !important;
 border-radius:10px !important;padding:8px 14px !important;margin:0 !important;
 cursor:pointer;
}
div[role="radiogroup"] label > div:first-child {display:none !important;}
div[role="radiogroup"] label p,
div[role="radiogroup"] label span {color:#FFFFFF !important;font-weight:700 !important;}
div[role="radiogroup"] label:has(input:checked) {
 background:#D4B062 !important;border:1px solid #D4B062 !important;
}
div[role="radiogroup"] label:has(input:checked) p,
div[role="radiogroup"] label:has(input:checked) span {color:#101A2A !important;}
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stChatInput"] textarea {
  background:#1B2A40 !important;
  color:#FFFFFF !important;
  -webkit-text-fill-color:#FFFFFF !important;
  border:1px solid #3A4E6B !important;
  border-radius:9px !important;
  opacity:1 !important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder,
[data-testid="stChatInput"] textarea::placeholder {
  color:#8FA1B8 !important;
  -webkit-text-fill-color:#8FA1B8 !important;
  opacity:1 !important;
}
[data-testid="stTextInput"] > div > div,
[data-testid="stNumberInput"] > div > div,
[data-testid="stDateInput"] > div > div {
  background:#1B2A40 !important;
}
[data-testid="stNumberInput"] button {
  background:#243650 !important;color:#FFFFFF !important;border-color:#3A4E6B !important;
}
[data-testid="stNumberInput"] button * {color:#FFFFFF !important;fill:#FFFFFF !important;}
[data-testid="stChatInput"] {background:#1B2A40 !important;border-radius:12px !important;}
[data-testid="stChatInput"] button svg {fill:#FFFFFF !important;}
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {background:#0E1624 !important;}
[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
[data-testid="stMultiSelect"] div[data-baseweb="select"] > div {
  background:#1B2A40 !important;
  border:1px solid #3A4E6B !important;
}
[data-testid="stSelectbox"] *,
[data-testid="stMultiSelect"] * {
  color:#FFFFFF !important;
  -webkit-text-fill-color:#FFFFFF !important;
}
div[data-baseweb="popover"],div[data-baseweb="menu"],
div[data-baseweb="popover"] *,div[data-baseweb="menu"] *,
li[role="option"],li[role="option"] * {
  background:#1B2A40 !important;
  color:#FFFFFF !important;
  -webkit-text-fill-color:#FFFFFF !important;
}
li[role="option"]:hover,li[role="option"]:hover * {background:#2D3F5A !important;}
.stButton button,.stDownloadButton button {
  background:#162235 !important;
  border:1px solid #D4B062 !important;
  border-radius:10px !important;
  min-height:44px !important;
  font-weight:750 !important;
  width:100% !important;
}
.stButton button, .stButton button *,
.stDownloadButton button, .stDownloadButton button * {
  color:#FFFFFF !important;
  font-weight:750 !important;
}
.stButton button:hover {background:#1F3250 !important;}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"],
.stDownloadButton button {
  background:linear-gradient(120deg,#E3C985,#D4B062) !important;
  border:1px solid #D4B062 !important;
}
.stButton button[kind="primary"], .stButton button[kind="primary"] *,
.stButton button[data-testid="stBaseButton-primary"],
.stButton button[data-testid="stBaseButton-primary"] *,
.stDownloadButton button, .stDownloadButton button * {
  color:#101A2A !important;
}
[data-testid="stExpander"] details {
  background:#162235 !important;border:1px solid #2D3F5A !important;border-radius:12px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {color:#FFFFFF !important;font-weight:750 !important;}
[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stExpander"] span {color:#E3EAF3 !important;}
[data-testid="stExpander"] summary [data-testid="stIconMaterial"],
[data-testid="stExpander"] summary > span:first-child:not(:only-child),
[data-testid="stExpander"] summary svg {
  display:none !important;
  font-size:0 !important;
  width:0 !important;
  height:0 !important;
  margin:0 !important;
  padding:0 !important;
  overflow:hidden !important;
  visibility:hidden !important;
}
[data-testid="stExpander"] summary {
  display:flex !important;
  align-items:center !important;
  gap:10px !important;
  position:relative !important;
}
[data-testid="stExpander"] summary::after {
  content:"▾";
  margin-left:auto;
  color:#D4B062 !important;
  font-family:Arial,"Segoe UI",sans-serif !important;
  font-size:18px;
  line-height:1;
}
[data-testid="stExpander"] details[open] > summary::after {
  content:"▴";
}
[data-testid="stChatMessage"] {
  background:#162235 !important;border:1px solid #2D3F5A !important;
  border-left:4px solid #D4B062 !important;border-radius:12px !important;
}
[data-testid="stChatMessage"] p,[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {color:#F2F6FB !important;line-height:1.7;}
[data-testid="stAlert"],
[data-testid="stAlertContainer"] {
  background:#1B2A40 !important;
  border:1px solid #3A4E6B !important;
  border-radius:12px !important;
}
[data-testid="stAlert"] *,
[data-testid="stAlertContainer"] * {
  background:transparent !important;
  color:#F2F6FB !important;
  -webkit-text-fill-color:#F2F6FB !important;
}
.preview {background:#162235;border:1px solid #2D3F5A;border-radius:12px;padding:22px;
 box-shadow:0 6px 20px rgba(0,0,0,.25);}
.preview h3 {text-align:center;color:#FFFFFF !important;}
.preview p {color:#E3EAF3 !important;}
.preview b {color:#FFFFFF !important;}
.footer {background:#162235;border:1px solid #D4B062;border-radius:16px;
 padding:22px;text-align:center;margin-top:30px;}
.footer-title {color:#E8D3A0 !important;font-size:21px;font-weight:850;}
.footer-copy {color:#DDE6F0 !important;font-size:13px;margin-top:5px;}
@media(max-width:768px) {
 .block-container {padding-left:1rem;padding-right:1rem;padding-top:1.2rem !important;}
 .hero {padding:30px 15px;border-radius:17px;}
 .hero-title {font-size:34px !important;}
 .section-heading {font-size:21px;}
 .feature-card,.info-card {padding:16px;min-height:0;}
}
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)

# =========================================================
# HELPERS
# =========================================================
def html(content):
    st.markdown(content, unsafe_allow_html=True)

def wide_button(*args, **kwargs):
    try:
        return st.button(*args, width="stretch", **kwargs)
    except TypeError:
        return st.button(*args, use_container_width=True, **kwargs)

def wide_download(*args, **kwargs):
    try:
        return st.download_button(*args, width="stretch", **kwargs)
    except TypeError:
        return st.download_button(*args, use_container_width=True, **kwargs)

def section_title(title, eyebrow=None):
    if eyebrow:
        html(f'<div class="eyebrow">{escape(str(eyebrow))}</div>')
    html(f'<div class="section-heading">{escape(str(title))}</div>')

def page_hero(kicker, title, subtitle, copy):
    html(
        '<div class="hero">'
        f'<div class="hero-kicker">{escape(kicker)}</div>'
        f'<div class="hero-title">{escape(title)}</div>'
        f'<div class="hero-sub">{escape(subtitle)}</div>'
        f'<div class="hero-copy">{escape(copy)}</div>'
        '</div>'
    )

def feature_card(icon, title, description):
    html(
        '<div class="feature-card">'
        f'<div class="feature-icon">{icon}</div>'
        f'<div class="feature-title">{escape(title)}</div>'
        f'<div class="feature-copy">{escape(description)}</div>'
        '</div>'
    )

def info_card(title, content):
    html(
        '<div class="info-card">'
        f'<div class="feature-title">{escape(title)}</div>'
        f'<div class="feature-copy">{content}</div>'
        '</div>'
    )

def set_page(page_name):
    st.session_state.nav_page = page_name

def latin_text(value):
    replacements = {
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2026": "...",
        "\u2022": "-", "\u00a0": " ",
    }
    value = str(value)
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value.encode("latin-1", "replace").decode("latin-1")

def valid_cnic(value):
    digits = "".join(ch for ch in str(value) if ch.isdigit())
    return len(digits) == 13

def fmt_date(value):
    try:
        return value.strftime("%d-%m-%Y")
    except Exception:
        return str(value)

def render_nav():
    st.radio(
        "Main navigation",
        PAGES,
        key="nav_page",
        horizontal=True,
        label_visibility="collapsed",
    )

def footer():
    st.divider()
    html(
        '<div class="disclaimer"><b>⚠️ Legal disclaimer:</b> Lexora AI provides general '
        'information and preliminary document drafts only. It is not a law firm and does '
        'not provide legal advice. Ask a qualified Pakistani lawyer to review documents '
        'before signing or use.</div>'
    )
    html(
        '<div class="footer">'
        '<div class="footer-title">⚖️ Lexora AI</div>'
        '<div class="footer-copy">Pakistan Legal Document Platform</div>'
        '<div class="footer-copy">English • اردو • Roman Urdu</div>'
        '<div class="footer-copy">University Project • 2026</div>'
        '</div>'
    )

# =========================================================
# HOME
# =========================================================
def page_home():
    page_hero(
        "LEGAL TECHNOLOGY • PAKISTAN",
        "⚖️ Lexora AI",
        "Legal clarity. Simplified document drafting.",
        "Prepare preliminary legal document drafts, explore basic Pakistani legal "
        "information, and ask questions in English, Urdu or Roman Urdu."
    )
    section_title("A simpler way to get started", "YOUR LEGAL WORKSPACE")
    cols = st.columns(3)
    cards = [
        ("📄", "Document Drafting", "Create preliminary rent agreements, affidavits and legal notices."),
        ("🤖", "AI Legal Assistant", "Ask general questions in English, Urdu or Roman Urdu."),
        ("📚", "Legal Information", "Explore introductory explanations of selected Pakistani laws."),
    ]
    for col, item in zip(cols, cards):
        with col:
            feature_card(*item)
    section_title("Start with a service", "QUICK ACCESS")
    b1, b2, b3 = st.columns(3)
    with b1:
        wide_button("Create a document →", key="home_docs", type="primary",
                    on_click=set_page, args=("📄 Documents",))
    with b2:
        wide_button("Ask the AI assistant →", key="home_ai",
                    on_click=set_page, args=("🤖 AI Assistant",))
    with b3:
        wide_button("Explore legal information →", key="home_law",
                    on_click=set_page, args=("📚 Legal Information",))
    section_title("How Lexora AI works", "THREE SIMPLE STEPS")
    steps = st.columns(3)
    for col, item in zip(steps, [
        ("01", "Choose", "Select the document type and preferred language."),
        ("02", "Add details", "Complete the form with accurate information."),
        ("03", "Review & download", "Preview your draft and download the PDF."),
    ]):
        with col:
            feature_card(*item)
    html('<div class="small-note"><b>Important:</b> Generated documents are preliminary drafts. '
         'Have them reviewed by a qualified Pakistani lawyer before signing or use.</div>')

# =========================================================
# PDF DOCUMENTS - PREMIUM build_pdf (Urdu COVER PAGE + English SAME)
# =========================================================
DOC_TITLES_UR = {
    "Rent Agreement": "کرایہ نامہ",
    "Affidavit": "حلف نامہ",
    "Legal Notice": "قانونی نوٹس",
}

PDF_CODES = {
    "Rent Agreement": "RA",
    "Affidavit": "AF",
    "Legal Notice": "LN",
}

DOC_TITLES_EN = {
    "Rent Agreement": "RENT AGREEMENT",
    "Affidavit": "AFFIDAVIT",
    "Legal Notice": "LEGAL NOTICE",
}

def build_pdf(details, language, document_type):
    urdu = language == "اردو"
    if document_type not in DOC_TITLES_UR:
        raise ValueError(f"Unknown document type: {document_type}")

    data = {}
    for en_label, _ur_label, value in details:
        data[en_label] = "" if value is None else str(value).strip()

    def v(key):
        return data.get(key, "")

    today = date.today().strftime("%d-%m-%Y")
    ref = f"LX-{PDF_CODES[document_type]}-{date.today().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
    ns_values = ("Not specified", "درج نہیں")

    # ---------- URDU PDF - ENGLISH SAMPLE STYLE / COVER PAGE ----------
    if urdu:
        font_path = Path(__file__).resolve().parent / "NotoNastaliqUrdu-Regular.ttf"
        if not font_path.is_file():
            raise FileNotFoundError(
                "Urdu font missing. Place NotoNastaliqUrdu-Regular.ttf "
                "in the same folder as app.py."
            )
        pdf = FPDF(format="A4")
        pdf.set_margins(18, 28, 18)
        pdf.set_auto_page_break(auto=True, margin=25)
        pdf.add_font("Noto", fname=str(font_path))
        if not hasattr(pdf, "set_text_shaping"):
            raise RuntimeError("Urdu shaping unavailable. Install fpdf2 and uharfbuzz.")
        try:
            pdf.set_text_shaping(use_shaping_engine=True, direction="rtl", script="arab", language="urd")
        except Exception as exc:
            raise RuntimeError("Urdu shaping could not start. Check fpdf2, uharfbuzz and font.") from exc

        NAVY = (14, 30, 50)
        GOLD = (198, 164, 91)
        CREAM = (250, 248, 240)
        WHITE = (255, 255, 255)
        TEXT = (35, 47, 62)
        MUTED = (110, 115, 125)

        def draw_border():
            pdf.set_draw_color(*GOLD)
            pdf.set_line_width(0.8)
            pdf.rect(9, 9, 192, 279)

        def ur_header():
            pdf.set_fill_color(*CREAM)
            pdf.rect(0, 0, 210, 297, style="F")
            draw_border()
            pdf.set_y(13)
            pdf.set_font("Noto", size=11)
            pdf.set_text_color(*NAVY)
            pdf.cell(174, 8, "Lexora AI", align="C")
            pdf.set_draw_color(*GOLD)
            pdf.line(18, 24, 192, 24)
            pdf.set_y(29)

        def ur_footer():
            pdf.set_draw_color(*GOLD)
            pdf.line(18, 278, 192, 278)
            pdf.set_y(280)
            pdf.set_font("Noto", size=7)
            pdf.set_text_color(*MUTED)
            pdf.cell(174, 5, f"صفحہ نمبر: {pdf.page_no()}", align="C")

        pdf.header = ur_header
        pdf.footer = ur_footer

        # COVER PAGE
        pdf.add_page()
        pdf.set_fill_color(*NAVY)
        pdf.rect(0, 0, 210, 297, style="F")
        pdf.set_draw_color(*GOLD)
        pdf.set_line_width(1.2)
        pdf.rect(9, 9, 192, 279)
        pdf.set_line_width(0.5)
        pdf.rect(13, 13, 184, 271)
        pdf.set_y(43)
        pdf.set_text_color(*GOLD)
        pdf.set_font("Noto", size=18)
        pdf.cell(174, 16, "Lexora AI", align="C")
        pdf.ln(13)
        pdf.set_text_color(*WHITE)
        pdf.set_font("Noto", size=25)
        pdf.multi_cell(174, 20, DOC_TITLES_UR[document_type], align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        pdf.set_text_color(230, 215, 180)
        pdf.set_font("Noto", size=11)
        pdf.multi_cell(174, 12, "پاکستان کے لیے ابتدائی قانونی مسودہ", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(18)
        pdf.set_draw_color(*GOLD)
        pdf.line(48, pdf.get_y(), 162, pdf.get_y())
        pdf.ln(15)

        box_y = pdf.get_y()
        pdf.set_fill_color(*WHITE)
        pdf.set_draw_color(*GOLD)
        pdf.rect(25, box_y, 160, 83, style="DF")
        pdf.set_xy(32, box_y + 8)
        pdf.set_text_color(*NAVY)
        pdf.set_font("Noto", size=14)
        pdf.cell(146, 12, "دستاویز کی معلومات", align="C")
        pdf.set_draw_color(*GOLD)
        pdf.line(38, box_y + 23, 172, box_y + 23)
        pdf.set_xy(34, box_y + 29)
        pdf.set_text_color(*TEXT)
        pdf.set_font("Noto", size=10)
        cover_info = [
            ("حوالہ نمبر", ref),
            ("تاریخ اجرا", today),
            ("دستاویز کی قسم", DOC_TITLES_UR[document_type]),
            ("زبان", "اردو"),
            ("حیثیت", "ابتدائی مسودہ"),
        ]
        for label, value in cover_info:
            pdf.multi_cell(142, 9, f"{label}: {value}", align="R", new_x="LMARGIN", new_y="NEXT")
            pdf.set_x(34)

        pdf.set_y(235)
        pdf.set_text_color(230, 215, 180)
        pdf.set_font("Noto", size=10)
        pdf.multi_cell(174, 10, "یہ دستاویز ابتدائی مسودہ ہے۔ استعمال سے پہلے مستند وکیل سے جائزہ کروائیں۔", align="C")

        def interior_header():
            ur_header()
        pdf.header = interior_header

        # DETAILS PAGE
        pdf.add_page()

        def ur_section(title):
            if pdf.get_y() > 250:
                pdf.add_page()
            pdf.ln(3)
            pdf.set_fill_color(*NAVY)
            pdf.set_text_color(*WHITE)
            pdf.set_font("Noto", size=13)
            pdf.multi_cell(174, 13, title, align="R", fill=True, padding=2, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(3)

        def ur_row(label, value):
            if pdf.get_y() > 245:
                pdf.add_page()
            if not value or value in ns_values:
                value = "درج نہیں"
            pdf.set_text_color(*GOLD)
            pdf.set_font("Noto", size=10)
            pdf.multi_cell(174, 9, label, align="R", new_x="LMARGIN", new_y="NEXT")
            pdf.set_fill_color(*WHITE)
            pdf.set_draw_color(225, 210, 175)
            pdf.set_text_color(*TEXT)
            pdf.set_font("Noto", size=11)
            pdf.multi_cell(174, 12, str(value), border="B", fill=True, align="R", padding=2, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)

        if document_type == "Rent Agreement":
            ur_section("فریقین کی تفصیلات")
            ur_row("مالک مکان کا نام", v("Landlord"))
            ur_row("کرایہ دار کا نام", v("Tenant"))
            ur_section("جائیداد اور کرایہ کی تفصیلات")
            ur_row("جائیداد کا مکمل پتہ", v("Property Address"))
            ur_row("ماہانہ کرایہ", v("Monthly Rent"))
            ur_row("ضمانتی رقم", v("Security Deposit"))
            ur_row("کرایہ ادا کرنے کی تاریخ", v("Payment Date"))
            ur_row("معاہدے کی مدت", v("Duration"))
            ur_row("معاہدے کی تاریخ آغاز", v("Start Date"))
            ur_section("شرائط و ضوابط")
            ur_row("مرمت اور دیکھ بھال کی ذمہ داری", v("Maintenance"))
            ur_row("معاہدہ ختم کرنے کی شرائط", v("Termination Conditions"))
            ur_section("دستخط اور گواہان")
            ur_row("مالک مکان کے دستخط", v("Landlord Signature"))
            ur_row("کرایہ دار کے دستخط", v("Tenant Signature"))
            ur_row("پہلے گواہ کا نام", v("First Witness"))
            ur_row("دوسرے گواہ کا نام", v("Second Witness"))
        elif document_type == "Affidavit":
            ur_section("درخواست گزار کی تفصیلات")
            ur_row("درخواست گزار کا نام", v("Applicant Name"))
            ur_row("والد کا نام", v("Father's Name"))
            ur_row("شناختی کارڈ نمبر", v("CNIC Number"))
            ur_row("مکمل پتہ", v("Address"))
            ur_section("بیان حلفی")
            ur_row("بیان", v("Statement"))
            ur_row("تاریخ", v("Date"))
            ur_section("دستخط")
            ur_row("درخواست گزار کے دستخط", v("Applicant Signature"))
        else:
            ur_section("فریقین کی تفصیلات")
            ur_row("نوٹس بھیجنے والے کا نام", v("Sender Name"))
            ur_row("نوٹس بھیجنے والے کا پتہ", v("Sender Address"))
            ur_row("نوٹس وصول کرنے والے کا نام", v("Receiver Name"))
            ur_row("نوٹس وصول کرنے والے کا پتہ", v("Receiver Address"))
            ur_section("قانونی نوٹس کی تفصیلات")
            ur_row("موضوع", v("Subject"))
            ur_row("نوٹس کی مکمل تفصیلات", v("Notice Details"))
            ur_row("جواب دینے کی مدت", v("Reply Period"))
            ur_row("نوٹس کی تاریخ", v("Notice Date"))
            ur_section("دستخط")
            ur_row("دستخط", v("Signature"))

        if pdf.get_y() > 245:
            pdf.add_page()
        pdf.ln(5)
        pdf.set_draw_color(*GOLD)
        pdf.line(18, pdf.get_y(), 192, pdf.get_y())
        pdf.ln(5)
        pdf.set_fill_color(245, 240, 225)
        pdf.set_text_color(*TEXT)
        pdf.set_font("Noto", size=9)
        pdf.multi_cell(174, 12, "اہم قانونی نوٹ: یہ دستاویز صرف ایک ابتدائی مسودہ ہے۔ دستخط کرنے یا استعمال کرنے سے پہلے کسی مستند پاکستانی وکیل سے اس کا جائزہ ضرور کروائیں۔", align="R", fill=True, padding=3, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(8)
        pdf.set_text_color(*NAVY)
        pdf.set_font("Noto", size=15)
        pdf.cell(174, 12, "Lexora AI", align="C")
        filename = f"LexoraAI_Urdu_{document_type.replace(' ', '_')}.pdf"
        label = "اردو PDF ڈاؤن لوڈ کریں"
        return bytes(pdf.output()), filename, label

    # ---------- ENGLISH PREMIUM PDF ----------
    pdf = FPDF(format="A4")
    pdf.set_margins(18, 32, 18)
    pdf.set_auto_page_break(auto=True, margin=22)
    def en_header():
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(20, 36, 58)
        pdf.cell(174, 8, "LEXORA AI", align="L", new_x="RIGHT", new_y="LAST")
        pdf.set_font("Helvetica", size=8)
        pdf.set_text_color(100, 110, 125)
        pdf.cell(0, 8, f"Ref: {ref}  |  Date: {today}", align="R", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(198, 164, 91)
        pdf.set_line_width(0.8)
        pdf.line(18, pdf.get_y()+1, 192, pdf.get_y()+1)
        pdf.ln(4)
    def en_footer():
        pdf.set_y(-18)
        pdf.set_font("Helvetica", size=8)
        pdf.set_text_color(120, 130, 145)
        pdf.cell(174, 6, "Preliminary draft - Have it reviewed by a qualified Pakistani lawyer before signing.", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(174, 6, f"Page {pdf.page_no()}", align="C")
    pdf.header = en_header
    pdf.footer = en_footer
    pdf.add_page()
    pdf.set_text_color(20, 36, 58)
    pdf.set_font("Helvetica", "B", 22)
    pdf.multi_cell(174, 12, DOC_TITLES_EN[document_type], align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.set_text_color(90, 100, 115)
    pdf.multi_cell(174, 6, "PRELIMINARY LEGAL DRAFT  |  PAKISTAN", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    def en_section(title):
        pdf.ln(3)
        pdf.set_fill_color(22, 34, 53)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(174, 9, "  " + latin_text(title), fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(20, 36, 58)
        pdf.ln(2)

    def en_row(label, value):
        if not value or value in ns_values:
            value = "Not specified"
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(20, 36, 58)
        pdf.cell(174, 6, latin_text(label) + ":", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=10)
        pdf.set_text_color(40, 52, 67)
        pdf.multi_cell(174, 6, latin_text(value), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)

    if document_type == "Rent Agreement":
        en_section("PARTIES")
        en_row("Landlord", v("Landlord"))
        en_row("Tenant", v("Tenant"))
        en_section("PROPERTY & RENT DETAILS")
        en_row("Property Address", v("Property Address"))
        en_row("Monthly Rent", v("Monthly Rent"))
        en_row("Security Deposit", v("Security Deposit"))
        en_row("Payment Date", v("Payment Date"))
        en_row("Duration", v("Duration"))
        en_row("Start Date", v("Start Date"))
        en_section("TERMS & CONDITIONS")
        en_row("Maintenance", v("Maintenance"))
        en_row("Termination Conditions", v("Termination Conditions"))
        en_section("SIGNATURES & WITNESSES")
        en_row("Landlord Signature", v("Landlord Signature"))
        en_row("Tenant Signature", v("Tenant Signature"))
        en_row("First Witness", v("First Witness"))
        en_row("Second Witness", v("Second Witness"))
    elif document_type == "Affidavit":
        en_section("APPLICANT DETAILS")
        en_row("Applicant Name", v("Applicant Name"))
        en_row("Father's Name", v("Father's Name"))
        en_row("CNIC Number", v("CNIC Number"))
        en_row("Address", v("Address"))
        en_section("STATEMENT")
        en_row("Statement", v("Statement"))
        en_row("Date", v("Date"))
        en_section("SIGNATURE")
        en_row("Applicant Signature", v("Applicant Signature"))
    else:
        en_section("PARTIES")
        en_row("Sender Name", v("Sender Name"))
        en_row("Sender Address", v("Sender Address"))
        en_row("Receiver Name", v("Receiver Name"))
        en_row("Receiver Address", v("Receiver Address"))
        en_section("NOTICE DETAILS")
        en_row("Subject", v("Subject"))
        en_row("Notice Details", v("Notice Details"))
        en_row("Reply Period", v("Reply Period"))
        en_row("Notice Date", v("Notice Date"))
        en_section("SIGNATURE")
        en_row("Signature", v("Signature"))

    pdf.ln(5)
    pdf.set_draw_color(198, 164, 91)
    pdf.line(18, pdf.get_y(), 192, pdf.get_y())
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(90, 100, 115)
    pdf.multi_cell(174, 6, "Important: This is a preliminary draft only. A qualified Pakistani lawyer should review this document before signing or use.", new_x="LMARGIN", new_y="NEXT")
    filename = f"LexoraAI_English_{document_type.replace(' ', '_')}.pdf"
    label = "Download English PDF"
    return bytes(pdf.output()), filename, label

def show_preview(document_type, language, details):
    if language == "اردو":
        title = DOC_TITLES_UR[document_type]
        rows = "".join(
            f'<p dir="rtl" style="text-align:right;line-height:2">'
            f'<b>{escape(label)}:</b> {escape(str(value))}</p>'
            for _, label, value in details
        )
    else:
        title = document_type.upper()
        rows = "".join(
            f'<p style="line-height:1.75"><b>{escape(label)}:</b> '
            f'{escape(str(value))}</p>'
            for label, _, value in details
        )
    html(
        '<div class="preview">'
        f'<h3>{escape(title)}</h3><hr>{rows}'
        '<p style="font-size:12px;color:#B8C5D6 !important;border-top:1px solid #2D3F5A;padding-top:12px">'
        'Preliminary draft — have it reviewed by a qualified Pakistani lawyer.</p></div>'
    )

def page_documents():
    page_hero(
        "DOCUMENT STUDIO", "📄 Create a Legal Document",
        "A structured starting point for your legal paperwork.",
        "Choose a document, select your language and complete the details. "
        "Review the draft carefully before signing or using it."
    )
    section_title("1. Choose your document", "DOCUMENT TYPE")
    labels = {
        "Rent Agreement": "🏠 Rent Agreement",
        "Affidavit": "📜 Affidavit",
        "Legal Notice": "⚖️ Legal Notice",
    }
    selected = st.radio("Document type", list(labels.values()), horizontal=True,
                        label_visibility="collapsed", key="document_choice")
    document = next(k for k, v in labels.items() if v == selected)
    section_title("2. Choose your language", "LANGUAGE")
    language = st.radio("Output language", ["English", "اردو"],
                        horizontal=True, key="document_language")
    urdu = language == "اردو"
    NS = "درج نہیں" if urdu else "Not specified"
    BLANK = "________________"
    st.divider()
    details = []
    checks = []
    if document == "Rent Agreement":
        st.subheader("🏠 " + ("کرایہ نامہ کی تفصیلات" if urdu else "Rent agreement details"))
        left, right = st.columns(2)
        with left:
            landlord = st.text_input("مالک مکان کا پورا نام" if urdu else "Landlord full name", key="rent_landlord")
            tenant = st.text_input("کرایہ دار کا پورا نام" if urdu else "Tenant full name", key="rent_tenant")
            rent = st.number_input("ماہانہ کرایہ (PKR)" if urdu else "Monthly rent (PKR)",
                                   min_value=0, step=1000, key="rent_amount")
            payment = st.text_input("کرایہ ادا کرنے کی تاریخ" if urdu else "Monthly rent payment date", key="rent_payment")
            start = st.date_input("معاہدے کی تاریخ آغاز" if urdu else "Agreement start date", key="rent_start")
        with right:
            address = st.text_area("جائیداد کا مکمل پتہ" if urdu else "Full property address", key="rent_address", height=95)
            deposit = st.number_input("ضمانتی رقم (PKR)" if urdu else "Security deposit (PKR)",
                                      min_value=0, step=1000, key="rent_deposit")
            duration = st.text_input("معاہدے کی مدت" if urdu else "Agreement duration", key="rent_duration")
            maintenance = st.text_area("مرمت اور دیکھ بھال کی ذمہ داری" if urdu else "Maintenance responsibilities", key="rent_maintenance", height=75)
        termination = st.text_area("معاہدہ ختم کرنے کی شرائط" if urdu else "Termination conditions", key="rent_termination")
        c1, c2 = st.columns(2)
        with c1:
            landlord_sign = st.text_input("مالک مکان کے دستخط" if urdu else "Landlord signature/name", key="rent_lsign")
            witness1 = st.text_input("پہلے گواہ کا نام" if urdu else "First witness name", key="rent_w1")
        with c2:
            tenant_sign = st.text_input("کرایہ دار کے دستخط" if urdu else "Tenant signature/name", key="rent_tsign")
            witness2 = st.text_input("دوسرے گواہ کا نام" if urdu else "Second witness name", key="rent_w2")
        details = [
            ("Landlord", "مالک مکان", landlord.strip()),
            ("Tenant", "کرایہ دار", tenant.strip()),
            ("Property Address", "جائیداد کا پتہ", address.strip()),
            ("Monthly Rent", "ماہانہ کرایہ", f"{rent:,} روپے" if urdu else f"{rent:,} PKR"),
            ("Security Deposit", "ضمانتی رقم", f"{deposit:,} روپے" if urdu else f"{deposit:,} PKR"),
            ("Payment Date", "کرایہ ادا کرنے کی تاریخ", payment.strip() or NS),
            ("Duration", "معاہدے کی مدت", duration.strip()),
            ("Start Date", "تاریخ آغاز", fmt_date(start)),
            ("Maintenance", "مرمت اور دیکھ بھال", maintenance.strip() or NS),
            ("Termination Conditions", "معاہدہ ختم کرنے کی شرائط", termination.strip() or NS),
            ("Landlord Signature", "مالک مکان کے دستخط", landlord_sign.strip() or BLANK),
            ("Tenant Signature", "کرایہ دار کے دستخط", tenant_sign.strip() or BLANK),
            ("First Witness", "پہلا گواہ", witness1.strip() or BLANK),
            ("Second Witness", "دوسرا گواہ", witness2.strip() or BLANK),
        ]
        checks = [
            ("Landlord name", bool(landlord.strip())),
            ("Tenant name", bool(tenant.strip())),
            ("Property address", bool(address.strip())),
            ("Monthly rent (must be above 0)", rent > 0),
            ("Agreement duration", bool(duration.strip())),
        ]
    elif document == "Affidavit":
        st.subheader("📜 " + ("حلف نامہ کی تفصیلات" if urdu else "Affidavit details"))
        left, right = st.columns(2)
        with left:
            applicant = st.text_input("درخواست گزار کا پورا نام" if urdu else "Applicant full name", key="aff_applicant")
            father = st.text_input("والد کا نام" if urdu else "Father's name", key="aff_father")
            cnic = st.text_input("شناختی کارڈ نمبر" if urdu else "CNIC number", key="aff_cnic",
                                 placeholder="35202-1234567-1")
        with right:
            address = st.text_area("مکمل پتہ" if urdu else "Complete address", key="aff_address", height=95)
            affidavit_date = st.date_input("حلف نامے کی تاریخ" if urdu else "Affidavit date", key="aff_date")
            signature = st.text_input("درخواست گزار کے دستخط" if urdu else "Applicant signature/name", key="aff_sign")
        statement = st.text_area("حلف نامے کا بیان" if urdu else "Affidavit statement", height=150, key="aff_statement")
        details = [
            ("Applicant Name", "درخواست گزار کا نام", applicant.strip()),
            ("Father's Name", "والد کا نام", father.strip()),
            ("CNIC Number", "شناختی کارڈ نمبر", cnic.strip()),
            ("Address", "پتہ", address.strip()),
            ("Statement", "بیان", statement.strip()),
            ("Date", "تاریخ", fmt_date(affidavit_date)),
            ("Applicant Signature", "درخواست گزار کے دستخط", signature.strip() or BLANK),
        ]
        checks = [
            ("Applicant name", bool(applicant.strip())),
            ("Father's name", bool(father.strip())),
            ("CNIC number (13 digits)", valid_cnic(cnic)),
            ("Complete address", bool(address.strip())),
            ("Affidavit statement", bool(statement.strip())),
        ]
    else:
        st.subheader("⚖️ " + ("قانونی نوٹس کی تفصیلات" if urdu else "Legal notice details"))
        left, right = st.columns(2)
        with left:
            sender = st.text_input("نوٹس بھیجنے والے کا پورا نام" if urdu else "Sender full name", key="notice_sender")
            sender_address = st.text_area("نوٹس بھیجنے والے کا پتہ" if urdu else "Sender address", height=90, key="notice_saddr")
            receiver = st.text_input("نوٹس وصول کرنے والے کا پورا نام" if urdu else "Receiver full name", key="notice_receiver")
            receiver_address = st.text_area("نوٹس وصول کرنے والے کا پتہ" if urdu else "Receiver address", height=90, key="notice_raddr")
        with right:
            subject = st.text_input("قانونی نوٹس کا موضوع" if urdu else "Legal notice subject", key="notice_subject")
            days = st.number_input("جواب دینے کے لیے دن" if urdu else "Days allowed for reply",
                                   min_value=1, step=1, key="notice_days")
            notice_date = st.date_input("نوٹس کی تاریخ" if urdu else "Notice date", key="notice_date")
            signature = st.text_input("دستخط" if urdu else "Sender signature/name", key="notice_sign")
        notice_details = st.text_area("قانونی نوٹس کی مکمل تفصیلات" if urdu else "Full details of legal notice",
                                      height=160, key="notice_details")
        details = [
            ("Sender Name", "نوٹس بھیجنے والے کا نام", sender.strip()),
            ("Sender Address", "نوٹس بھیجنے والے کا پتہ", sender_address.strip()),
            ("Receiver Name", "نوٹس وصول کرنے والے کا نام", receiver.strip()),
            ("Receiver Address", "نوٹس وصول کرنے والے کا پتہ", receiver_address.strip()),
            ("Subject", "موضوع", subject.strip()),
            ("Notice Details", "نوٹس کی تفصیلات", notice_details.strip()),
            ("Reply Period", "جواب دینے کی مدت", f"{days} دن" if urdu else f"{days} days"),
            ("Notice Date", "نوٹس کی تاریخ", fmt_date(notice_date)),
            ("Signature", "دستخط", signature.strip() or BLANK),
        ]
        checks = [
            ("Sender name", bool(sender.strip())),
            ("Sender address", bool(sender_address.strip())),
            ("Receiver name", bool(receiver.strip())),
            ("Receiver address", bool(receiver_address.strip())),
            ("Notice subject", bool(subject.strip())),
            ("Full details of notice", bool(notice_details.strip())),
        ]
    st.divider()
    st.caption("Complete the required fields before generating your PDF.")
    if wide_button("✨ Generate Document / دستاویز تیار کریں",
                   type="primary", key="generate_document"):
        missing = [name for name, ok in checks if not ok]
        if missing:
            st.error("Please complete or correct: " + ", ".join(missing) + ".")
            st.session_state.pop("generated_document", None)
        else:
            try:
                with st.spinner("Preparing your document..."):
                    pdf_data, filename, download_label = build_pdf(details, language, document)
                st.session_state.generated_document = {
                    "data": pdf_data, "filename": filename,
                    "download_label": download_label, "details": details,
                    "language": language, "document": document,
                }
                st.success("Your preliminary document draft is ready.")
            except Exception as exc:
                st.error(f"PDF generation error: {exc}")
    generated = st.session_state.get("generated_document")
    if generated:
        if generated["document"] == document and generated["language"] == language:
            section_title("3. Review your document", "DOCUMENT PREVIEW")
            show_preview(document, language, generated["details"])
            wide_download(
                generated["download_label"], data=generated["data"],
                file_name=generated["filename"], mime="application/pdf",
                key="download_generated_pdf"
            )
        else:
            st.info("Your previous preview belongs to another document type or language. Generate the current selection again.")
    html('<div class="small-note"><b>Legal reminder:</b> Requirements for stamp paper, '
         'attestation, witnesses and registration may vary. Ask a qualified Pakistani lawyer '
         'to review the draft before use.</div>')

# =========================================================
# LEGAL INFORMATION
# =========================================================
LEGAL_SOURCE_NOTE = (
    "General information only. Laws may be amended. Verify the current text through "
    "the official Pakistan Code website (pakistancode.gov.pk) or a qualified lawyer."
)
LEGAL_TOPICS = [
    ("Constitution of Pakistan (1973)", "constitution fundamental rights articles parliament judiciary",
     "**What it is:** The Constitution is the supreme law of Pakistan.\n\n"
     "**Topics:** Fundamental Rights (Articles 8–28), Principles of Policy (Articles 29–40), "
     "Parliament, Provinces and Judiciary.\n\nArticle 8 addresses laws inconsistent with Fundamental Rights."),
    ("Fundamental Rights (Articles 8–28)", "fundamental rights article 9 10 10a 14 15 16 17 18 19 19a 20 23 25 25a arrest fair trial equality",
     "**Commonly discussed provisions:** Article 9 (security of person), Article 10 (arrest and detention), "
     "Article 10A (fair trial), Article 14 (dignity), Article 19 (speech), Article 19A (information), "
     "Article 20 (religion), Article 23 (property), Article 25 (equality) and Article 25A (education).\n\n"
     "Rights may be subject to constitutional conditions and restrictions."),
    ("Pakistan Penal Code, 1860 (PPC)", "ppc penal code crime theft cheating 302 379 420 489-f 506",
     "**What it is:** The PPC defines many criminal offences and punishments.\n\n"
     "Common references include section 302 (qatl-i-amd), 379 (theft), 420 (cheating), "
     "489-F (dishonestly issuing a cheque) and 506 (criminal intimidation). Verify current amendments."),
    ("Code of Criminal Procedure, 1898 (CrPC)", "crpc fir section 154 bail 497 498 arrest investigation",
     "**What it is:** The CrPC sets out procedures for criminal cases, including reporting, investigation, "
     "arrest, bail and trial.\n\nCommon references include section 154 (FIR/information in cognizable cases), "
     "section 497 (bail in non-bailable offences) and section 498 (bail powers). Bail depends on the facts and law."),
    ("Code of Civil Procedure, 1908 (CPC)", "cpc civil suit plaint written statement injunction appeal section 9 section 80",
     "**What it is:** The CPC explains civil court procedure, from filing a suit to execution of a decree.\n\n"
     "Common references: section 9 (civil court jurisdiction, subject to legal bars), section 80 "
     "(notice before certain suits against Government), Order VII (plaint), Order VIII (written statement) "
     "and Order XXXIX (temporary injunctions)."),
    ("Family Laws", "family law marriage nikah divorce talaq khula custody guardians maintenance",
     "**Relevant laws may include:** Muslim Family Laws Ordinance, 1961; Family Courts Act, 1964; "
     "Dissolution of Muslim Marriages Act, 1939; and Guardians and Wards Act, 1890.\n\n"
     "Applicable law and procedure may depend on the facts and province."),
    ("Basic Legal Procedures", "procedure fir legal notice complaint civil suit affidavit oath commissioner",
     "**FIR:** For information about a cognizable offence, approach the relevant police station. "
     "If registration is refused, legal remedies may be available.\n\n"
     "**Legal notice:** State the relevant facts and demand, and keep proof of sending and delivery.\n\n"
     "**Civil suit:** A plaint is filed before a court with jurisdiction.\n\n"
     "**Affidavit:** State facts truthfully and follow the attestation requirements of the authority."),
]

def page_legal_info():
    page_hero("LEGAL KNOWLEDGE", "📚 Pakistani Legal Information",
              "Understand common legal topics in simpler language.",
              "Browse introductory notes about selected Pakistani laws and procedures. "
              "Use official legal texts for verification.")
    st.caption(LEGAL_SOURCE_NOTE)
    query = st.text_input("Search legal topics", placeholder="Try: bail, FIR, khula, Article 10",
                          key="legal_search").strip().lower()
    count = 0
    for title, keywords, body in LEGAL_TOPICS:
        if query and query not in (title + " " + keywords + " " + body).lower():
            continue
        count += 1
        with st.expander(title, expanded=bool(query)):
            st.markdown(body)
    if count == 0:
        st.warning("No topic matched your search. Try a different keyword.")
    st.info(LEGAL_SOURCE_NOTE)

# =========================================================
# FAQ
# =========================================================
FAQS = [
    ("What is a legal notice?", "A formal written communication that informs another person of a claim, demand or intended legal action. Requirements depend on the matter and applicable law."),
    ("What is an affidavit?", "A written statement of facts made on oath or affirmation. It may need attestation by an authorised person."),
    ("What is a rent agreement?", "A document recording terms between landlord and tenant, commonly including names, address, rent, deposit, duration and responsibilities."),
    ("What is an FIR?", "FIR means First Information Report. Section 154 of the Code of Criminal Procedure deals with information relating to a cognizable offence."),
    ("What is bail?", "Bail is release from custody subject to legal conditions while proceedings continue. The competent court decides under applicable law."),
    ("How do I write an application?", "Include the date, recipient, subject, respectful greeting, clear explanation, requested action and contact details."),
    ("What is Khula?", "A legal process through which a wife may seek dissolution of marriage. Discuss the applicable procedure with a qualified family lawyer."),
    ("Can I use a Lexora AI document directly in court?", "Do not assume a generated draft is ready for court use. Have it reviewed and adapted by a qualified Pakistani lawyer."),
    ("Does Lexora AI provide legal advice?", "No. It provides general legal information and preliminary document drafts only."),
    ("Can I create a document in Urdu?", "Yes. Urdu PDF generation requires NotoNastaliqUrdu-Regular.ttf and compatible PDF dependencies."),
    ("Which languages can I use with the AI Assistant?", "You can ask questions in English, Urdu or Roman Urdu."),
]

def page_faq():
    page_hero("HELP CENTRE", "❓ Frequently Asked Questions",
              "Quick answers to common document and legal-information questions.",
              "Search the questions below. For advice about your own legal matter, consult a qualified lawyer.")
    query = st.text_input("Search FAQs", placeholder="Try: bail, affidavit, rent",
                          key="faq_search").strip().lower()
    count = 0
    for question, answer in FAQS:
        if query and query not in (question + " " + answer).lower():
            continue
        count += 1
        with st.expander(question, expanded=bool(query)):
            st.write(answer)
    if count == 0:
        st.warning("No FAQ matched your search. Try another word or ask the AI Assistant.")

# =========================================================
# ABOUT
# =========================================================
def page_about():
    page_hero("ABOUT THE PLATFORM", "ℹ️ About Lexora AI",
              "A student-built legal technology project focused on Pakistan.",
              "Lexora AI brings preliminary document drafting, introductory legal information "
              "and an AI question-answering interface into one simple workspace.")
    info_card("Our purpose",
              "Lexora AI helps users prepare preliminary legal document drafts in English and Urdu, "
              "understand basic legal terms and find general information.")
    info_card("What the platform offers",
              "• Rent agreement, affidavit and legal notice drafts<br>"
              "• English and Urdu PDF generation<br>"
              "• AI assistant for English, Urdu and Roman Urdu questions<br>"
              "• Introductory legal information and searchable FAQs")
    info_card("Responsible use",
              "AI-generated information can be incomplete or incorrect. The platform is not a law firm "
              "and does not create a lawyer-client relationship. Consult a qualified Pakistani lawyer "
              "before taking legal action or signing a document.")

# =========================================================
# GROQ AI ASSISTANT
# =========================================================
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
MAX_HISTORY = 12
SYSTEM_PROMPT = """
You are Lexora AI, a helpful assistant for Pakistani legal documents and basic legal information.
LANGUAGE:
- Reply in the same language the user writes in: English, Urdu or Roman Urdu.
- Use simple words and explain legal terms clearly.
SCOPE:
- Keep answers relevant to Pakistan unless the user asks otherwise.
- Explain general concepts and document structure.
- Never claim to be a lawyer or give a final legal opinion.
ANSWER:
- Give a short answer first, then key points and practical next steps.
- End with a brief reminder that a qualified lawyer should verify case-specific matters.
STRICT RULES:
1. Never invent laws, sections, articles, citations or judgments.
2. Mention a section/article only when highly certain; otherwise say it needs verification.
3. If you do not know, say so clearly.
4. Do not promise a legal outcome.
5. For arrest, criminal cases, property disputes, custody or major financial matters,
   recommend prompt advice from a qualified Pakistani lawyer.
6. Encourage verification against current official legal texts, including pakistancode.gov.pk.
"""
EXAMPLE_QUESTIONS = [
    "What is an FIR and how is it registered?",
    "Rent agreement mein kya kya likhna chahiye?",
    "قانونی نوٹس کیا ہوتا ہے؟",
]

def get_groq_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
        return str(key).strip()
    except Exception:
        return ""

def get_lexora_answer(messages):
    api_key = get_groq_key()
    if not api_key:
        return None, "GROQ_API_KEY is missing. Add it to Streamlit Secrets."
    response = None
    try:
        response = requests.post(
            GROQ_API_URL,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"model": GROQ_MODEL, "messages": messages, "temperature": 0.3, "max_tokens": 2000},
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        if not isinstance(answer, str) or not answer.strip():
            return None, "The AI returned an empty response. Please try again."
        return answer.strip(), None
    except requests.exceptions.Timeout:
        return None, "The request timed out. Check your internet connection and try again."
    except requests.exceptions.HTTPError:
        try:
            message = response.json().get("error", {}).get("message", response.text[:400])
        except Exception:
            message = response.text[:400] if response is not None else "Unknown error"
        return None, f"Groq API error: {message}"
    except requests.exceptions.RequestException as exc:
        return None, f"Connection error: {exc}"
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        return None, f"Unexpected AI response format: {exc}"

def start_new_chat():
    current = st.session_state.get("lexora_chat", [])
    if current:
        title = current[0]["content"].strip().replace("\n", " ")[:40]
        st.session_state.setdefault("lexora_archive", []).append({"title": title or "Chat", "messages": list(current)})
    st.session_state.lexora_chat = []

def queue_prompt(text):
    st.session_state.pending_prompt = text

def page_chat():
    if "lexora_chat" not in st.session_state:
        st.session_state.lexora_chat = []
    if "lexora_archive" not in st.session_state:
        st.session_state.lexora_archive = []
    page_hero("LEXORA AI ASSISTANT", "🤖 Your Legal AI Assistant",
              "Ask in English, Urdu or Roman Urdu.",
              "Get general explanations about Pakistani legal concepts and document drafting. "
              "Avoid sharing passwords, CNIC images or unnecessary sensitive information.")
    left, right = st.columns(2)
    with left:
        wide_button("＋ New Chat", key="chat_new", on_click=start_new_chat)
    with right:
        if wide_button("Clear Current Chat", key="chat_clear"):
            st.session_state.lexora_chat = []
            st.rerun()
    if st.session_state.lexora_archive:
        with st.expander("Previous conversations"):
            options = list(range(len(st.session_state.lexora_archive)))
            selected = st.selectbox(
                "Choose a previous chat", options,
                format_func=lambda i: f"{i + 1}. {st.session_state.lexora_archive[i]['title']}",
                key="old_chat_choice"
            )
            if wide_button("Load selected chat", key="load_old_chat"):
                st.session_state.lexora_chat = list(st.session_state.lexora_archive[selected]["messages"])
                st.rerun()
    if not st.session_state.lexora_chat:
        st.caption("Try an example question:")
        for i, question in enumerate(EXAMPLE_QUESTIONS):
            wide_button(question, key=f"example_{i}", on_click=queue_prompt, args=(question,))
    for message in st.session_state.lexora_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    typed = st.chat_input("Write your question here... / اپنا سوال لکھیں")
    prompt = typed or st.session_state.pop("pending_prompt", None)
    if prompt:
        st.session_state.lexora_chat.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Lexora AI is preparing a response..."):
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                messages.extend(st.session_state.lexora_chat[-MAX_HISTORY:])
                answer, error = get_lexora_answer(messages)
                if error:
                    st.error(error)
                    st.session_state.lexora_chat.pop()
                else:
                    st.markdown(answer)
                    st.session_state.lexora_chat.append({"role": "assistant", "content": answer})
    if st.session_state.lexora_chat:
        conversation = "\n\n".join(
            ("You" if m["role"] == "user" else "Lexora AI") + ":\n" + m["content"]
            for m in st.session_state.lexora_chat
        )
        conversation += ("\n\nDisclaimer: AI-generated information is not a substitute for "
            "professional legal advice.")
        wide_download("⬇️ Download this conversation", data=conversation,
            file_name="LexoraAI_Chat.txt", mime="text/plain", key="download_chat")
    html('<div class="small-note">Lexora AI provides general information, not legal advice. '
         'For urgent or case-specific matters, contact a qualified Pakistani lawyer.</div>')

# =========================================================
# MAIN ROUTER
# =========================================================
render_nav()
st.divider()
current_page = st.session_state.nav_page
if current_page == "🏠 Home":
    page_home()
elif current_page == "📄 Documents":
    page_documents()
elif current_page == "🤖 AI Assistant":
    page_chat()
elif current_page == "📚 Legal Information":
    page_legal_info()
elif current_page == "❓ FAQ":
    page_faq()
elif current_page == "ℹ️ About":
    page_about()
footer()
