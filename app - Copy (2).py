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
# STYLING
# =========================================================
STYLE = """
<style>
:root {
  --navy:#14243A; --navy2:#203A59; --gold:#C6A45B;
  --gold-soft:#F5EEDC; --ink:#1D2939; --muted:#667085;
  --line:#E4E8EF; --surface:#FFFFFF; --canvas:#F5F7FA;
}
.stApp {background:var(--canvas)!important; color:var(--ink)!important;}
/* Global readable text: keep normal text dark on light surfaces */
.stApp, .stApp p, .stApp li, .stApp label, .stApp span,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] span,
.stApp [data-testid="stMarkdownContainer"] div {
  color:var(--ink);
}
[data-testid="stHeader"] {background:rgba(245,247,250,.94);}
footer {visibility:hidden;}
.block-container {max-width:1220px; padding-top:1rem; padding-bottom:3rem;}
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1,
.stApp h2, .stApp h3, .stApp h4, .stApp span {
  font-family:Inter,"Segoe UI",Arial,sans-serif;
}
h1,h2,h3,h4 {color:var(--navy)!important; letter-spacing:-.02em;}
[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] *,
.stApp label {color:var(--navy)!important;font-weight:650!important;}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] * {color:var(--muted)!important;}
hr {border-color:var(--line)!important;}
.hero {
 background:linear-gradient(120deg,#101F34 0%,#1D3858 70%,#294968 100%);
 border:1px solid rgba(198,164,91,.8); border-radius:22px;
 padding:45px 24px; text-align:center; color:white;
 box-shadow:0 16px 38px rgba(20,36,58,.13); margin:8px 0 26px;
}
.hero-kicker {color:#E5D4A9!important;font-size:12px;font-weight:800;
 letter-spacing:.16em;text-transform:uppercase;margin-bottom:12px;}
.hero-title {color:#fff!important;font-size:clamp(34px,5vw,56px);
 font-weight:850;letter-spacing:-.04em;line-height:1.1;margin:0;}
.hero-sub {color:#F3E8CE!important;font-size:clamp(16px,2vw,21px);
 font-weight:650;margin-top:13px;}
.hero-copy {color:#E0E7EF!important;font-size:15px;max-width:740px;
 margin:12px auto 0;line-height:1.75;}
.eyebrow {font-size:11px;font-weight:800;letter-spacing:.13em;
 text-transform:uppercase;color:#9A7A39;margin:26px 0 5px;}
.section-heading {font-size:24px;font-weight:800;color:var(--navy);
 margin:4px 0 15px;padding-bottom:10px;border-bottom:1px solid var(--line);}
.feature-card,.info-card {
 background:#fff;border:1px solid var(--line);border-radius:16px;
 padding:20px;box-shadow:0 5px 18px rgba(20,36,58,.045);height:100%;
}
.feature-icon {width:46px;height:46px;border-radius:13px;background:var(--gold-soft);
 display:flex;align-items:center;justify-content:center;font-size:23px;margin-bottom:12px;}
.feature-title {font-size:18px;font-weight:800;color:var(--navy);margin-bottom:7px;}
.feature-copy {font-size:14px;color:var(--muted);line-height:1.65;}
.info-card {border-left:4px solid var(--gold);margin:12px 0;}
.small-note {background:#F8F5EC;border:1px solid #E9DFC6;border-radius:12px;
 padding:13px 16px;color:#5F512F;font-size:13px;line-height:1.65;margin-top:16px;}
div[role="radiogroup"] {gap:7px!important;flex-wrap:wrap!important;}
div[role="radiogroup"] label {
 background:#fff!important;border:1px solid var(--line)!important;
 border-radius:10px!important;padding:8px 12px!important;margin:0!important;
}
div[role="radiogroup"] label p {color:var(--navy)!important;font-weight:700!important;}
div[role="radiogroup"] label:has(input:checked) {
 background:var(--navy)!important;border-color:var(--navy)!important;
}
div[role="radiogroup"] label:has(input:checked) p {color:#fff!important;}
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,[data-testid="stDateInput"] input {
 background:#fff!important;color:#172B43!important;
 -webkit-text-fill-color:#172B43!important;border:1px solid #C9D2DE!important;
 border-radius:9px!important;opacity:1!important;
}
[data-testid="stTextInput"] input::placeholder,[data-testid="stTextArea"] textarea::placeholder {
 color:#78879A!important;-webkit-text-fill-color:#78879A!important;opacity:1!important;
}
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
 background:#fff!important;color:#172B43!important;border:1px solid #C9D2DE!important;
}

/* Ensure every visible widget label and value has strong contrast */
[data-testid="stWidgetLabel"] *,
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stNumberInput"] label,
[data-testid="stDateInput"] label,
[data-testid="stSelectbox"] label,
[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
 color:#14243A!important;
}
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stSelectbox"] *,
[data-testid="stMultiSelect"] *,
[data-testid="stChatInput"] textarea {
 color:#172B43!important;
 -webkit-text-fill-color:#172B43!important;
}
[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stCaptionContainer"] * {
 color:#24364B!important;
}
div[data-baseweb="popover"],div[data-baseweb="menu"],
div[data-baseweb="popover"] *,div[data-baseweb="menu"] *,
li[role="option"],li[role="option"] * {
 background:#FFFFFF!important;
 color:#172B43!important;
 -webkit-text-fill-color:#172B43!important;
}

.stButton button,.stDownloadButton button {
 border-radius:10px!important;min-height:44px!important;font-weight:750!important;
}
.stButton button {background:#fff!important;border:1px solid var(--gold)!important;color:var(--navy)!important;}
.stButton button p,.stButton button span {color:var(--navy)!important;font-weight:750!important;}
.stButton button[kind="primary"],.stButton button[data-testid="stBaseButton-primary"] {
 background:linear-gradient(120deg,#203A59,#14243A)!important;border:1px solid #14243A!important;
}
.stButton button[kind="primary"] p,.stButton button[kind="primary"] span,
.stButton button[data-testid="stBaseButton-primary"] p {color:#fff!important;}
.stDownloadButton button {background:linear-gradient(120deg,#D7BC7B,#C6A45B)!important;width:100%!important;}
.stDownloadButton button p,.stDownloadButton button span {color:#172B43!important;font-weight:800!important;}
[data-testid="stExpander"] details {background:#fff!important;border:1px solid var(--line)!important;border-radius:12px!important;}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary * {color:var(--navy)!important;font-weight:750!important;}
[data-testid="stChatMessage"] {background:#fff!important;border:1px solid var(--line)!important;border-left:4px solid var(--gold)!important;border-radius:12px!important;}
[data-testid="stChatMessage"] p,[data-testid="stChatMessage"] li {color:var(--ink)!important;line-height:1.7;}
[data-testid="stChatInput"],[data-testid="stChatInput"] textarea {background:#fff!important;color:#172B43!important;}
.preview {background:#fff;border:1px solid #D9DEE7;border-radius:12px;padding:22px;box-shadow:0 5px 18px rgba(20,36,58,.05);}
.preview h3 {text-align:center;color:#14243A!important;}
.footer {background:var(--navy);border:1px solid var(--gold);border-radius:16px;
 padding:22px;text-align:center;margin-top:30px;}
.footer-title {color:#E8D6AA!important;font-size:21px;font-weight:850;}
.footer-copy {color:#E6EBF1!important;font-size:13px;margin-top:5px;}
@media(max-width:768px) {
 .block-container {padding-left:1rem;padding-right:1rem;padding-top:.6rem;}
 .hero {padding:30px 15px;border-radius:17px;}
 .hero-title {font-size:34px!important;}
 .section-heading {font-size:21px;}
 .feature-card,.info-card {padding:16px;}
}

/* =====================================================
   FINAL LIGHT THEME: NO BLACK / DARK BACKGROUNDS
   Keep all text readable on every page and widget.
===================================================== */
:root {
  --navy:#183653; --navy2:#294968; --gold:#B58A36;
  --gold-soft:#FFF6DF; --ink:#1B2D42; --muted:#53657A;
  --line:#DCE3EC; --surface:#FFFFFF; --canvas:#F7F9FC;
}
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
  background:#F7F9FC !important;
  color:#1B2D42 !important;
}
[data-testid="stHeader"] {background:#F7F9FC !important;}
[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] {
  color:#26384D;
}
h1,h2,h3,h4,h5,h6,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] * {
  color:#183653 !important;
}
/* Light hero instead of a dark banner */
.hero {
  background:linear-gradient(120deg,#FFFFFF 0%,#F2F6FB 100%) !important;
  border:1px solid #D8C28E !important;
  box-shadow:0 10px 28px rgba(24,54,83,.08) !important;
}
.hero-kicker {color:#8A6825 !important;}
.hero-title {color:#183653 !important;}
.hero-sub {color:#294968 !important;}
.hero-copy {color:#40536A !important;}
/* Cards and content surfaces */
.feature-card,.info-card,.preview,
[data-testid="stExpander"] details,
[data-testid="stChatMessage"] {
  background:#FFFFFF !important;
  color:#26384D !important;
  border-color:#DCE3EC !important;
}
.feature-title,.preview h3 {color:#183653 !important;}
.feature-copy {color:#53657A !important;}
/* Navigation radio buttons */
div[role="radiogroup"] label {
  background:#FFFFFF !important;
  border:1px solid #DCE3EC !important;
}
div[role="radiogroup"] label p,
div[role="radiogroup"] label span {color:#183653 !important;}
div[role="radiogroup"] label:has(input:checked) {
  background:#FFF3D5 !important;
  border:1px solid #B58A36 !important;
}
div[role="radiogroup"] label:has(input:checked) p,
div[role="radiogroup"] label:has(input:checked) span {
  color:#183653 !important;
}
/* Text entry fields */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stChatInput"] textarea {
  background:#FFFFFF !important;
  color:#1B2D42 !important;
  -webkit-text-fill-color:#1B2D42 !important;
  border:1px solid #BFCBDA !important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder {
  color:#718096 !important;
  -webkit-text-fill-color:#718096 !important;
  opacity:1 !important;
}
/* Select boxes and dropdown menus */
[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
[data-testid="stMultiSelect"] div[data-baseweb="select"] > div,
div[data-baseweb="popover"],div[data-baseweb="menu"],
div[data-baseweb="popover"] *,div[data-baseweb="menu"] *,
li[role="option"],li[role="option"] * {
  background:#FFFFFF !important;
  color:#1B2D42 !important;
  -webkit-text-fill-color:#1B2D42 !important;
}
/* Buttons: white or soft gold, never black */
.stButton button,.stDownloadButton button {
  background:#FFFFFF !important;
  color:#183653 !important;
  border:1px solid #B58A36 !important;
  border-radius:10px !important;
  min-height:44px !important;
  font-weight:750 !important;
}
.stButton button *, .stDownloadButton button * {
  color:#183653 !important;
}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"],
.stDownloadButton button {
  background:#F5E7C2 !important;
  border:1px solid #B58A36 !important;
}
/* Expanders, alerts, captions and footer */
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {color:#183653 !important;}
[data-testid="stAlert"], [data-testid="stAlert"] p,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {color:#34485F !important;}
.footer {
  background:#FFFFFF !important;
  border:1px solid #D8C28E !important;
}
.footer-title {color:#183653 !important;}
.footer-copy {color:#53657A !important;}
.small-note {
  background:#FFF9EA !important;
  color:#594B2C !important;
  border-color:#E8D9B5 !important;
}
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)


# =========================================================
# HELPERS
# =========================================================
def html(content):
    st.markdown(content, unsafe_allow_html=True)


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
    st.warning(
        "Legal disclaimer: Lexora AI provides general information and preliminary "
        "document drafts only. It is not a law firm and does not provide legal advice. "
        "Ask a qualified Pakistani lawyer to review documents before signing or use."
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
        st.button("Create a document →", key="home_docs", type="primary",
                  use_container_width=True, on_click=set_page, args=("📄 Documents",))
    with b2:
        st.button("Ask the AI assistant →", key="home_ai",
                  use_container_width=True, on_click=set_page, args=("🤖 AI Assistant",))
    with b3:
        st.button("Explore legal information →", key="home_law",
                  use_container_width=True, on_click=set_page, args=("📚 Legal Information",))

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
    pdf = FPDF(format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_title(f"Lexora AI - {document_type}")

    if language == "اردو":
        font_path = Path(__file__).resolve().parent / "NotoNastaliqUrdu-Regular.ttf"
        if not font_path.is_file():
            raise FileNotFoundError(
                "Urdu font file missing. Place NotoNastaliqUrdu-Regular.ttf "
                "in the same folder as app.py."
            )
        pdf.add_font("Noto", fname=str(font_path))
        if not hasattr(pdf, "set_text_shaping"):
            raise RuntimeError(
                "Urdu shaping is unavailable. Install the listed fpdf2 and uharfbuzz dependencies."
            )
        try:
            pdf.set_text_shaping(
                use_shaping_engine=True, direction="rtl", script="arab", language="urd"
            )
        except Exception as exc:
            raise RuntimeError(
                "Urdu shaping could not start. Check fpdf2, uharfbuzz and the Urdu font."
            ) from exc

        pdf.set_font("Noto", size=19)
        pdf.multi_cell(180, 18, DOC_TITLES_UR[document_type], align="R",
                       wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(198, 164, 91)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(7)
        pdf.set_font("Noto", size=13)
        for _, ur_label, value in details:
            text = f"{ur_label}: {value}"
            pdf.multi_cell(180, 17, text, align="R", wrapmode="CHAR",
                           new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)
        pdf.ln(5)
        pdf.multi_cell(
            180, 17,
            "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ دستخط یا استعمال سے پہلے "
            "پاکستانی وکیل سے اس کا جائزہ ضرور کروائیں۔",
            align="R", wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT"
        )
        filename = f"LexoraAI_Urdu_{document_type.replace(' ', '_')}.pdf"
        label = "اردو PDF ڈاؤن لوڈ کریں"
    else:
        titles = {
            "Rent Agreement": "RENT AGREEMENT",
            "Affidavit": "AFFIDAVIT",
            "Legal Notice": "LEGAL NOTICE",
        }
        pdf.set_font("Helvetica", "B", 18)
        pdf.set_text_color(20, 36, 58)
        pdf.multi_cell(180, 12, titles[document_type], align="C",
                       new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(198, 164, 91)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(7)
        for en_label, _, value in details:
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(20, 36, 58)
            pdf.multi_cell(180, 7, latin_text(en_label) + ":",
                           new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", size=11)
            pdf.set_text_color(40, 52, 67)
            pdf.multi_cell(180, 7, latin_text(value),
                           new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)
        pdf.ln(5)
        pdf.set_font("Helvetica", size=9)
        pdf.multi_cell(
            180, 6,
            "Important: This is a preliminary draft only. A qualified Pakistani "
            "lawyer should review this document before signing or use.",
            new_x="LMARGIN", new_y="NEXT"
        )
        filename = f"LexoraAI_English_{document_type.replace(' ', '_')}.pdf"
        label = "Download English PDF"

    return bytes(pdf.output()), filename, label


def show_preview(document_type, language, details):
    if language == "اردو":
        title = DOC_TITLES_UR[document_type]
        rows = "".join(
            f'<p dir="rtl" style="text-align:right;line-height:2;color:#24364B">'
            f'<b>{escape(label)}:</b> {escape(str(value))}</p>'
            for _, label, value in details
        )
    else:
        title = document_type.upper()
        rows = "".join(
            f'<p style="line-height:1.75;color:#24364B"><b>{escape(label)}:</b> '
            f'{escape(str(value))}</p>'
            for label, _, value in details
        )
    html(
        '<div class="preview">'
        f'<h3>{escape(title)}</h3><hr>{rows}'
        '<p style="font-size:12px;color:#667085;border-top:1px solid #E4E8EF;padding-top:12px">'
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
    st.divider()
    details = []
    required_ok = False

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
            ("Landlord", "مالک مکان", landlord),
            ("Tenant", "کرایہ دار", tenant),
            ("Property Address", "جائیداد کا پتہ", address),
            ("Monthly Rent", "ماہانہ کرایہ", f"{rent} روپے" if urdu else f"{rent} PKR"),
            ("Security Deposit", "ضمانتی رقم", f"{deposit} روپے" if urdu else f"{deposit} PKR"),
            ("Payment Date", "کرایہ ادا کرنے کی تاریخ", payment or "Not specified"),
            ("Duration", "معاہدے کی مدت", duration),
            ("Start Date", "تاریخ آغاز", str(start)),
            ("Maintenance", "مرمت اور دیکھ بھال", maintenance or "Not specified"),
            ("Termination Conditions", "معاہدہ ختم کرنے کی شرائط", termination or "Not specified"),
            ("Landlord Signature", "مالک مکان کے دستخط", landlord_sign or "________________"),
            ("Tenant Signature", "کرایہ دار کے دستخط", tenant_sign or "________________"),
            ("First Witness", "پہلا گواہ", witness1 or "________________"),
            ("Second Witness", "دوسرا گواہ", witness2 or "________________"),
        ]
        required_ok = bool(landlord.strip() and tenant.strip() and address.strip()
                           and duration.strip() and rent > 0)

    elif document == "Affidavit":
        st.subheader("📜 " + ("حلف نامہ کی تفصیلات" if urdu else "Affidavit details"))
        left, right = st.columns(2)
        with left:
            applicant = st.text_input("درخواست گزار کا پورا نام" if urdu else "Applicant full name", key="aff_applicant")
            father = st.text_input("والد کا نام" if urdu else "Father's name", key="aff_father")
            cnic = st.text_input("شناختی کارڈ نمبر" if urdu else "CNIC number", key="aff_cnic")
        with right:
            address = st.text_area("مکمل پتہ" if urdu else "Complete address", key="aff_address", height=95)
            affidavit_date = st.date_input("حلف نامے کی تاریخ" if urdu else "Affidavit date", key="aff_date")
            signature = st.text_input("درخواست گزار کے دستخط" if urdu else "Applicant signature/name", key="aff_sign")
        statement = st.text_area("حلف نامے کا بیان" if urdu else "Affidavit statement", height=150, key="aff_statement")
        details = [
            ("Applicant Name", "درخواست گزار کا نام", applicant),
            ("Father's Name", "والد کا نام", father),
            ("CNIC Number", "شناختی کارڈ نمبر", cnic),
            ("Address", "پتہ", address),
            ("Statement", "بیان", statement),
            ("Date", "تاریخ", str(affidavit_date)),
            ("Applicant Signature", "درخواست گزار کے دستخط", signature or "________________"),
        ]
        required_ok = bool(applicant.strip() and father.strip() and cnic.strip()
                           and address.strip() and statement.strip())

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
            ("Sender Name", "نوٹس بھیجنے والے کا نام", sender),
            ("Sender Address", "نوٹس بھیجنے والے کا پتہ", sender_address),
            ("Receiver Name", "نوٹس وصول کرنے والے کا نام", receiver),
            ("Receiver Address", "نوٹس وصول کرنے والے کا پتہ", receiver_address),
            ("Subject", "موضوع", subject),
            ("Notice Details", "نوٹس کی تفصیلات", notice_details),
            ("Reply Period", "جواب دینے کی مدت", f"{days} دن" if urdu else f"{days} days"),
            ("Notice Date", "نوٹس کی تاریخ", str(notice_date)),
            ("Signature", "دستخط", signature or "________________"),
        ]
        required_ok = bool(sender.strip() and sender_address.strip() and receiver.strip()
                           and receiver_address.strip() and subject.strip() and notice_details.strip())

    st.divider()
    st.caption("Complete the required fields before generating your PDF.")
    if st.button("✨ Generate Document / دستاویز تیار کریں",
                 type="primary", use_container_width=True, key="generate_document"):
        if not required_ok:
            st.error("Please complete all required fields before generating the document.")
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
            st.download_button(
                generated["download_label"], data=generated["data"],
                file_name=generated["filename"], mime="application/pdf",
                use_container_width=True, key="download_generated_pdf"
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
     "**Affidavit:** State facts truthfully and follow the attestation requirements of the authority.")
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
                "max_tokens": 1500,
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
            message = response.text[:400]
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
        st.button("＋ New Chat", key="chat_new", on_click=start_new_chat,
                  use_container_width=True)
    with right:
        if st.button("Clear Current Chat", key="chat_clear", use_container_width=True):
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
            if st.button("Load selected chat", key="load_old_chat"):
                st.session_state.lexora_chat = list(
                    st.session_state.lexora_archive[selected]["messages"]
                )
                st.rerun()

    for message in st.session_state.lexora_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Write your question here... / اپنا سوال لکھیں")
    if prompt:
        st.session_state.lexora_chat.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Lexora AI is preparing a response..."):
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                messages.extend(st.session_state.lexora_chat)
                answer, error = get_lexora_answer(messages)
                if error:
                    st.error(error)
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
        st.download_button(
            "⬇️ Download this conversation", data=conversation,
            file_name="LexoraAI_Chat.txt", mime="text/plain",
            use_container_width=True, key="download_chat"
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
