import streamlit as st
import requests
from fpdf import FPDF
from pathlib import Path
from html import escape
from datetime import date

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
# STYLING  (LIGHT THEME + NAVY TEXT + GOLD ACCENTS)
# =========================================================
STYLE = """
<style>
:root {
  color-scheme: light;
}

/* ---------- Base ---------- */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
  background:#F4F6FB !important;
  color:#14213D !important;
}

/* Hide Streamlit top bar (Fork / GitHub / menu) so nothing overlaps */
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

/* Font only on text elements (NOT on span, so Streamlit icons keep their icon font) */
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

/* ---------- Normal text: always dark navy ---------- */
.stApp p, .stApp li, .stApp label, .stApp span,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
  color:#14213D;
}
h1,h2,h3,h4,h5,h6 {color:#14213D !important; letter-spacing:-.02em;}
.stApp a {color:#1D4ED8 !important;}
[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] *,
.stApp label {color:#14213D !important; font-weight:700 !important;}
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {color:#475569 !important;}
hr {border-color:#CBD5E1 !important;}

/* ---------- Hero (navy banner, white text) ---------- */
.hero {
 background:linear-gradient(120deg,#14213D 0%,#1D3566 70%,#24407A 100%);
 border:2px solid #D4AF37; border-radius:22px;
 padding:45px 24px; text-align:center;
 box-shadow:0 14px 34px rgba(20,33,61,.28); margin:8px 0 26px;
}
.hero-kicker {color:#E8D3A0 !important;font-size:12px;font-weight:800;
 letter-spacing:.16em;text-transform:uppercase;margin-bottom:12px;}
.hero-title {color:#FFFFFF !important;font-size:clamp(34px,5vw,56px);
 font-weight:850;letter-spacing:-.04em;line-height:1.1;margin:0;}
.hero-sub {color:#F3E8CE !important;font-size:clamp(16px,2vw,21px);
 font-weight:650;margin-top:13px;}
.hero-copy {color:#E3EAF3 !important;font-size:15px;max-width:740px;
 margin:12px auto 0;line-height:1.75;}
.eyebrow {font-size:11px;font-weight:800;letter-spacing:.13em;
 text-transform:uppercase;color:#8A6A12 !important;margin:26px 0 5px;}
.section-heading {font-size:24px;font-weight:800;color:#14213D !important;
 margin:4px 0 15px;padding-bottom:10px;border-bottom:3px solid #D4AF37;}

/* ---------- Cards (white, gold accent) ---------- */
.feature-card,.info-card {
 background:#FFFFFF !important;border:1px solid #D9E0EC;border-top:4px solid #D4AF37;
 border-radius:16px;padding:20px;box-shadow:0 6px 18px rgba(20,33,61,.10);
 height:100%;min-height:185px;
}
.info-card {min-height:0;border-top:1px solid #D9E0EC;border-left:6px solid #D4AF37;margin:12px 0;}
.feature-icon {min-width:46px;width:fit-content;padding:0 12px;height:46px;border-radius:13px;
 background:#FFF6DD;border:1px solid #E6D09A;display:flex;align-items:center;
 justify-content:center;font-size:23px;margin-bottom:12px;color:#7A5B0A !important;font-weight:700;}
.feature-title {font-size:18px;font-weight:800;color:#14213D !important;margin-bottom:7px;}
.feature-copy {font-size:14px;color:#475569 !important;line-height:1.65;}
.small-note {background:#FFF8E1;border:1px solid #E6D09A;border-radius:12px;
 padding:13px 16px;color:#5B4A1A !important;font-size:13px;line-height:1.65;margin-top:16px;}
.small-note b {color:#14213D !important;}

/* ---------- Disclaimer ---------- */
.disclaimer {
 background:#FFF8E1;border:1px solid #E6D09A;border-left:5px solid #D4AF37;
 border-radius:12px;padding:16px 18px;color:#5B4A1A !important;
 font-size:14px;line-height:1.7;margin:8px 0 18px;
}
.disclaimer b {color:#14213D !important;}

/* ---------- Pill navigation (also used for document / language choice) ---------- */
div[role="radiogroup"] {gap:8px !important;flex-wrap:wrap !important;}
div[role="radiogroup"] label {
 background:#FFFFFF !important;border:2px solid #D4AF37 !important;
 border-radius:999px !important;padding:7px 16px !important;margin:2px !important;
 cursor:pointer;transition:all .25s ease;
}
div[role="radiogroup"] label > div:first-child {display:none !important;}
div[role="radiogroup"] label p,
div[role="radiogroup"] label span {color:#14213D !important;font-weight:700 !important;margin:0 !important;}
div[role="radiogroup"] label:hover {background:#FFF1C2 !important;}
div[role="radiogroup"] label:has(input:checked) {
 background:#14213D !important;border-color:#14213D !important;
}
div[role="radiogroup"] label:has(input:checked) p,
div[role="radiogroup"] label:has(input:checked) span {color:#FFFFFF !important;}

/* ---------- Inputs: white box, dark text ---------- */
[data-testid="stTextInput"] div[data-baseweb="input"],
[data-testid="stTextInput"] div[data-baseweb="base-input"],
[data-testid="stNumberInput"] div[data-baseweb="input"],
[data-testid="stNumberInput"] div[data-baseweb="base-input"],
[data-testid="stDateInput"] div[data-baseweb="input"],
[data-testid="stDateInput"] div[data-baseweb="base-input"],
[data-testid="stTextArea"] div[data-baseweb="textarea"],
[data-testid="stTextArea"] div[data-baseweb="base-input"],
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background-color:#FFFFFF !important;
  border:2px solid #D4AF37 !important;
  border-radius:10px !important;
}
[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stDateInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within {
  border-color:#14213D !important;
}
[data-testid="stDateInput"] div[data-baseweb] {border-color:#D4AF37 !important;}

.stApp input,
.stApp textarea {
  background-color:#FFFFFF !important;
  color:#14213D !important;
  -webkit-text-fill-color:#14213D !important;
  caret-color:#14213D !important;
  opacity:1 !important;
  font-weight:600 !important;
}
.stApp input::placeholder,
.stApp textarea::placeholder {
  color:#64748B !important;
  -webkit-text-fill-color:#64748B !important;
  opacity:1 !important;
}
[data-testid="stDateInput"] *,
[data-testid="stDateInput"] input {
  color:#14213D !important;
  -webkit-text-fill-color:#14213D !important;
  opacity:1 !important;
  font-weight:600 !important;
}
[data-testid="stSelectbox"] div[data-baseweb="select"] *,
[data-testid="stSelectbox"] input {
  color:#14213D !important;
  -webkit-text-fill-color:#14213D !important;
  opacity:1 !important;
  font-weight:600 !important;
}
[data-testid="stSelectbox"] svg,
[data-testid="stDateInput"] svg {fill:#14213D !important;color:#14213D !important;}
[data-testid="stNumberInput"] button {background-color:#EEF2F7 !important;color:#14213D !important;}
[data-testid="stNumberInput"] button svg {fill:#14213D !important;color:#14213D !important;}

/* Drop-down lists */
div[data-baseweb="menu"],
ul[role="listbox"] {background-color:#FFFFFF !important;}
ul[role="listbox"] *,
div[data-baseweb="menu"] *,
li[role="option"],
li[role="option"] * {
  color:#14213D !important;
  -webkit-text-fill-color:#14213D !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {background-color:#FFF1C2 !important;}

/* ---------- Buttons ---------- */
.stButton button,.stDownloadButton button {
  background:#FFFFFF !important;
  border:2px solid #D4AF37 !important;
  border-radius:10px !important;
  min-height:44px !important;
  font-weight:750 !important;
  width:100% !important;
  box-shadow:0 3px 8px rgba(20,33,61,.12);
}
.stButton button, .stButton button *,
.stDownloadButton button, .stDownloadButton button * {
  color:#14213D !important;
  font-weight:750 !important;
}
.stButton button:hover {background:#FFF1C2 !important;}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"],
.stDownloadButton button {
  background:linear-gradient(120deg,#EBCF7F,#D4AF37) !important;
  border:2px solid #D4AF37 !important;
}
.stButton button[kind="primary"]:hover,
.stButton button[data-testid="stBaseButton-primary"]:hover,
.stDownloadButton button:hover {background:#E5C25A !important;}

/* ---------- Expanders ---------- */
[data-testid="stExpander"] details {
  background:#FFFFFF !important;border:1px solid #D4AF37 !important;border-radius:12px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {color:#14213D !important;font-weight:750 !important;}
[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stExpander"] span {color:#1E293B !important;line-height:1.7;}
[data-testid="stExpander"] strong {color:#14213D !important;}
/* Hide the icon-font arrow (can show as "_arrow_right" text) and use a plain arrow */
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
  color:#8A6A12 !important;
  font-family:Arial,"Segoe UI",sans-serif !important;
  font-size:18px;
  line-height:1;
}
[data-testid="stExpander"] details[open] > summary::after {content:"▴";}

/* ---------- Chat ---------- */
[data-testid="stChatMessage"] {
  background:#FFFFFF !important;border:1px solid #CBD5E1 !important;
  border-left:5px solid #D4AF37 !important;border-radius:14px !important;
}
[data-testid="stChatMessage"] p,[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] h1,[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,[data-testid="stChatMessage"] h4 {
  color:#14213D !important;line-height:1.7;
}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {unicode-bidi:plaintext;}

pre,[data-testid="stCode"],[data-testid="stCode"] pre {
  background-color:#EEF2F7 !important;border:1px solid #CBD5E1 !important;border-radius:10px !important;
}
pre code,pre code span,[data-testid="stCode"] code,[data-testid="stCode"] span {
  background-color:transparent !important;color:#0B1E3F !important;
}
code {background-color:#EEF2F7 !important;color:#0B1E3F !important;border-radius:6px;padding:2px 6px;}

[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {background-color:#F4F6FB !important;}
[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] div[data-baseweb="textarea"],
[data-testid="stChatInput"] div[data-baseweb="base-input"] {background-color:#FFFFFF !important;}
[data-testid="stChatInput"] {border:2px solid #D4AF37 !important;border-radius:14px !important;}
[data-testid="stChatInput"] textarea {
  color:#14213D !important;-webkit-text-fill-color:#14213D !important;font-size:16px !important;
}
[data-testid="stChatInputSubmitButton"],
[data-testid="stChatInput"] button {background-color:#D4AF37 !important;border-radius:10px !important;}
[data-testid="stChatInputSubmitButton"] svg,
[data-testid="stChatInput"] button svg {fill:#14213D !important;color:#14213D !important;}

[data-testid="stSpinner"],[data-testid="stSpinner"] * {color:#14213D !important;}

/* ---------- Alerts ---------- */
[data-testid="stAlert"],
[data-testid="stAlertContainer"] {
  background-color:#FFF8E1 !important;
  border:1px solid #D4AF37 !important;
  border-radius:12px !important;
}
[data-testid="stAlert"] *,
[data-testid="stAlertContainer"] * {
  background:transparent !important;
  color:#14213D !important;
  -webkit-text-fill-color:#14213D !important;
}

/* ---------- Preview & footer ---------- */
.preview {background:#FFFFFF;border:1px solid #D4AF37;border-radius:12px;padding:22px;
 box-shadow:0 6px 18px rgba(20,33,61,.10);}
.preview h3 {text-align:center;color:#14213D !important;}
.preview p {color:#1E293B !important;}
.preview b {color:#14213D !important;}
.footer {background:#14213D;border:2px solid #D4AF37;border-radius:16px;
 padding:22px;text-align:center;margin-top:30px;}
.footer-title {color:#F4C76B !important;font-size:21px;font-weight:850;}
.footer-copy {color:#E3EAF3 !important;font-size:13px;margin-top:5px;}

/* ---------- Soft fade-in ---------- */
@keyframes lexoraFade {
  from {opacity:0;transform:translateY(8px);}
  to   {opacity:1;transform:translateY(0);}
}
.hero,.feature-card,.info-card {animation:lexoraFade .5s ease both;}
.feature-card {transition:transform .25s ease, box-shadow .25s ease;}
.feature-card:hover {transform:translateY(-4px);box-shadow:0 10px 22px rgba(212,175,55,.35);}

@media(max-width:768px) {
 .block-container {padding-left:1rem;padding-right:1rem;padding-top:1.2rem !important;}
 .hero {padding:30px 15px;border-radius:17px;}
 .hero-title {font-size:34px !important;}
 .section-heading {font-size:21px;}
 .feature-card,.info-card {padding:16px;min-height:0;}
 .stApp input,.stApp textarea {font-size:16px !important;}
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
    """Full-width button that works on old and new Streamlit versions."""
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
# PDF DOCUMENTS
# =========================================================
DOC_TITLES_UR = {
    "Rent Agreement": "کرایہ نامہ",
    "Affidavit": "حلف نامہ",
    "Legal Notice": "قانونی نوٹس",
}


def build_pdf(details, language, document_type):

    URDU_SHAPING = dict(
        use_shaping_engine=True,
        direction="rtl",
        script="arab",
        language="urd"
    )

    class LexoraPDF(FPDF):

        shaping_active = False

        def header(self):

            # English header text must not go through the Urdu shaping engine
            if self.shaping_active:
                self.set_text_shaping(False)

            self.set_fill_color(14, 22, 36)
            self.rect(0, 0, 210, 28, "F")

            self.set_font("Helvetica", "B", 17)
            self.set_text_color(255, 255, 255)
            self.set_xy(15, 7)
            self.cell(100, 8, "LEXORA AI")

            self.set_font("Helvetica", "", 8)
            self.set_text_color(212, 176, 98)
            self.set_xy(15, 17)
            self.cell(150, 5, "PAKISTAN LEGAL DOCUMENT PLATFORM")

            self.set_draw_color(212, 176, 98)
            self.set_line_width(0.8)
            self.line(15, 28, 195, 28)

            self.set_y(37)

            if self.shaping_active:
                self.set_text_shaping(**URDU_SHAPING)

        def footer(self):

            if self.shaping_active:
                self.set_text_shaping(False)

            self.set_y(-17)
            self.set_draw_color(212, 176, 98)
            self.set_line_width(0.4)
            self.line(15, self.get_y(), 195, self.get_y())

            self.set_y(-13)
            self.set_font("Helvetica", "", 8)
            self.set_text_color(110, 120, 135)
            self.cell(130, 6, "LEXORA AI | Preliminary Legal Draft", align="L")
            self.cell(50, 6, f"Page {self.page_no()}", align="R")

            if self.shaping_active:
                self.set_text_shaping(**URDU_SHAPING)

    pdf = LexoraPDF(format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=23)
    pdf.add_page()
    pdf.set_title(f"Lexora AI - {document_type}")
    pdf.set_author("Lexora AI")

    is_urdu = language == "اردو"

    if is_urdu:
        font_path = Path(__file__).resolve().parent / "NotoNastaliqUrdu-Regular.ttf"

        if not font_path.is_file():
            raise FileNotFoundError(
                "Urdu font file missing. Place NotoNastaliqUrdu-Regular.ttf "
                "in the same folder as app.py."
            )

        pdf.add_font("Noto", fname=str(font_path))

        if not hasattr(pdf, "set_text_shaping"):
            raise RuntimeError(
                "Urdu shaping is unavailable. Install fpdf2 and uharfbuzz."
            )

        try:
            pdf.set_text_shaping(**URDU_SHAPING)
            pdf.shaping_active = True
        except Exception as exc:
            raise RuntimeError(
                "Urdu shaping could not start. Check fpdf2, uharfbuzz and the Urdu font."
            ) from exc

    # Document title
    titles_en = {
        "Rent Agreement": "RENT AGREEMENT",
        "Affidavit": "AFFIDAVIT",
        "Legal Notice": "LEGAL NOTICE",
    }

    title = DOC_TITLES_UR[document_type] if is_urdu else titles_en[document_type]

    if is_urdu:
        pdf.set_font("Noto", size=20)
        pdf.set_text_color(20, 36, 58)
        pdf.multi_cell(
            180, 19, title,
            align="R",
            wrapmode="CHAR",
            new_x="LMARGIN",
            new_y="NEXT"
        )
    else:
        pdf.set_font("Helvetica", "B", 19)
        pdf.set_text_color(20, 36, 58)
        pdf.multi_cell(
            180, 12, title,
            align="C",
            new_x="LMARGIN",
            new_y="NEXT"
        )

    # Date and gold divider (English text, so shaping is paused for Urdu)
    if is_urdu:
        pdf.set_text_shaping(False)

    pdf.ln(2)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(110, 120, 135)
    pdf.cell(
        180, 6,
        "Generated on: " + date.today().strftime("%d-%m-%Y"),
        align="C"
    )

    if is_urdu:
        pdf.set_text_shaping(**URDU_SHAPING)

    pdf.ln(9)
    pdf.set_draw_color(212, 176, 98)
    pdf.set_line_width(0.8)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(8)

    # Document information fields
    for en_label, ur_label, value in details:
        label = ur_label if is_urdu else en_label
        value = str(value).strip() or "________________"

        if is_urdu:
            # Urdu field heading
            pdf.set_fill_color(35, 49, 69)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font("Noto", size=12)
            pdf.multi_cell(
                180, 15, label,
                align="R",
                fill=True,
                wrapmode="CHAR",
                new_x="LMARGIN",
                new_y="NEXT"
            )

            # Urdu field content
            pdf.set_fill_color(246, 247, 249)
            pdf.set_text_color(35, 45, 60)
            pdf.set_font("Noto", size=12)
            pdf.multi_cell(
                180, 17, value,
                align="R",
                fill=True,
                wrapmode="CHAR",
                new_x="LMARGIN",
                new_y="NEXT"
            )

        else:
            # English field heading
            pdf.set_fill_color(35, 49, 69)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font("Helvetica", "B", 10)
            pdf.multi_cell(
                180, 8, latin_text(label),
                fill=True,
                new_x="LMARGIN",
                new_y="NEXT"
            )

            # English field content
            pdf.set_fill_color(246, 247, 249)
            pdf.set_text_color(35, 45, 60)
            pdf.set_font("Helvetica", "", 11)
            pdf.multi_cell(
                180, 8, latin_text(value),
                fill=True,
                new_x="LMARGIN",
                new_y="NEXT"
            )

        pdf.ln(3)

    # Signature section
    pdf.ln(5)
    pdf.set_draw_color(212, 176, 98)
    pdf.set_line_width(0.5)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(9)

    if is_urdu:
        pdf.set_font("Noto", size=12)
        pdf.set_text_color(35, 45, 60)
        pdf.multi_cell(
            180, 16,
            "دستخط اور تصدیق",
            align="R",
            wrapmode="CHAR",
            new_x="LMARGIN",
            new_y="NEXT"
        )
        pdf.ln(8)
        pdf.set_font("Noto", size=10)
        pdf.multi_cell(
            180, 15,
            "دستخط: ____________________       تاریخ: ____________________",
            align="R",
            wrapmode="CHAR",
            new_x="LMARGIN",
            new_y="NEXT"
        )
    else:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(20, 36, 58)
        pdf.cell(180, 7, "SIGNATURE & VERIFICATION")
        pdf.ln(14)

        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(60, 70, 85)
        pdf.cell(90, 7, "Signature: ____________________")
        pdf.cell(90, 7, "Date: ____________________")
        pdf.ln(12)

    # Legal disclaimer
    pdf.ln(5)
    pdf.set_fill_color(250, 246, 235)
    pdf.set_draw_color(212, 176, 98)
    pdf.set_text_color(80, 65, 38)

    if is_urdu:
        pdf.set_font("Noto", size=10)
        disclaimer = (
            "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ دستخط یا استعمال سے پہلے "
            "پاکستانی وکیل سے اس کا جائزہ ضرور کروائیں۔"
        )
        pdf.multi_cell(
            180, 15, disclaimer,
            border=1,
            fill=True,
            align="R",
            wrapmode="CHAR",
            new_x="LMARGIN",
            new_y="NEXT"
        )
        filename = f"LexoraAI_Urdu_{document_type.replace(' ', '_')}.pdf"
        label = "اردو PDF ڈاؤن لوڈ کریں"

    else:
        pdf.set_font("Helvetica", "", 9)
        disclaimer = (
            "IMPORTANT: This is a preliminary draft only. It is not a substitute "
            "for professional legal advice. A qualified Pakistani lawyer should "
            "review this document before signing or use."
        )
        pdf.multi_cell(
            180, 6, disclaimer,
            border=1,
            fill=True,
            align="L",
            new_x="LMARGIN",
            new_y="NEXT"
        )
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
    checks = []  # list of (field name, is_ok)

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

LANGUAGE
- Reply in the same language the user writes in: English, Urdu (اردو) or Roman Urdu.
- Use simple words. Explain legal terms in plain language.

PAKISTANI LEGAL TERMS YOU UNDERSTAND
FIR, bail, challan, nikah nama, talaq, khula, haq mehr, iqrarnama, mukhtar nama (power of attorney),
vakalatnama, hiba nama, registry, intiqal, fard, stay order, plaint (daawa), written statement,
decree, appeal, revision, oath commissioner, stamp paper, legal notice, affidavit (halaf nama).

ANSWER FORMAT
Use short headings and bullet points:
- **Short answer**
- **Key points**
- **What you can do next**
- **Please verify** (one line saying what a lawyer should confirm)

STRICT RULES
1. Never invent laws, sections, articles, citations or judgments.
2. Mention a section or article number only if you are highly certain. If you are not sure, describe the law in general words and say it must be verified on pakistancode.gov.pk or with a lawyer.
3. If you do not know, say so clearly.
4. You are not a lawyer. Do not give a final legal opinion or promise an outcome.
5. For serious matters (arrest, criminal cases, property disputes, custody, large money), advise consulting a qualified Pakistani lawyer.
6. Keep answers relevant to Pakistan unless the user asks otherwise.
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
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": GROQ_MODEL,
                "messages": messages,
                "temperature": 0.3,
                "max_tokens": 2000,
            },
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
        st.session_state.setdefault("lexora_archive", []).append({
            "title": title or "Chat",
            "messages": list(current),
        })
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
                st.session_state.lexora_chat = list(
                    st.session_state.lexora_archive[selected]["messages"]
                )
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
                    st.session_state.lexora_chat.pop()  # remove failed question
                else:
                    st.markdown(answer)
                    st.session_state.lexora_chat.append(
                        {"role": "assistant", "content": answer}
                    )

    if st.session_state.lexora_chat:
        conversation = "\n\n".join(
            ("You" if m["role"] == "user" else "Lexora AI") + ":\n" + m["content"]
            for m in st.session_state.lexora_chat
        )
        conversation += (
            "\n\nDisclaimer: AI-generated information is not a substitute for "
            "professional legal advice."
        )
        wide_download(
            "⬇️ Download this conversation", data=conversation,
            file_name="LexoraAI_Chat.txt", mime="text/plain",
            key="download_chat"
        )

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
