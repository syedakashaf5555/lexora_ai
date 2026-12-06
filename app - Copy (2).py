import requests
import streamlit as st
from fpdf import FPDF
from pathlib import Path
from html import escape

# =========================================================
# LEXORA AI — PREMIUM PAKISTAN LEGAL DOCUMENT PLATFORM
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
# PREMIUM NAVY / WHITE / SOFT GOLD THEME
# =========================================================
STYLE = """
<style>
:root {
  --navy:#14243A; --navy2:#203A59; --gold:#C6A45B; --gold-soft:#F5EEDC;
  --ink:#1D2939; --muted:#667085; --line:#E4E8EF; --surface:#FFFFFF;
  --canvas:#F5F7FA; --blue-soft:#EAF0F7; --green:#167653;
}
/* Phone ke dark mode me bhi hamesha light theme (config.toml ke baghair) */
:root, html, body { color-scheme:light only !important; }
.stApp,
[data-testid="stApp"],
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
section.main,
.main { background:var(--canvas)!important; color:var(--ink); }
[data-testid="stHeader"] { background:rgba(245,247,250,.92)!important; }
[data-testid="stToolbar"], [data-testid="stDecoration"] { background:transparent!important; }
[data-testid="stExpander"] details,
[data-testid="stExpander"] summary,
[data-testid="stExpanderDetails"],
[data-testid="stExpander"] details > div { background:#FFFFFF!important; }
[data-testid="stExpander"] summary:hover { background:#F5F7FA!important; }
[data-testid="stExpanderDetails"] *,
[data-testid="stExpanderDetails"] [data-testid="stMarkdownContainer"] * { color:#1D2939!important; }
[data-testid="stExpanderDetails"] strong { color:#14243A!important; }
[data-testid="stAlert"] { background:#FFFFFF!important; }
[data-testid="stAlert"] * { background:transparent!important; }
[data-testid="stForm"], [data-testid="stVerticalBlockBorderWrapper"] { background:transparent!important; }
footer {visibility:hidden;}
.block-container {max-width:1220px; padding-top:1.2rem; padding-bottom:3rem;}

/* FIX: font sirf text elements par lagao. span/div par NAHI,
   warna Streamlit ke Material icons (expander arrow) toot jate hain. */
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2,
.stApp h3, .stApp h4 {font-family:Inter, "Segoe UI", Arial, sans-serif;}

/* FIX: icon fonts ko hamesha unka apna font do */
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

.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li {color:var(--ink);}
h1,h2,h3,h4 {color:var(--navy)!important; letter-spacing:-.02em;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {color:var(--muted)!important;}
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *,
.stApp label {color:var(--navy)!important; font-weight:650!important;}
hr {border-color:var(--line)!important;}

/* Hero */
.hero {
 background:linear-gradient(120deg,#101F34 0%,#1D3858 70%,#294968 100%);
 border:1px solid rgba(198,164,91,.75); border-radius:24px;
 padding:54px 28px; text-align:center; color:white;
 box-shadow:0 18px 42px rgba(20,36,58,.14); margin:8px 0 28px;
}
.hero-kicker {color:#E5D4A9!important; font-size:12px; font-weight:800;
 letter-spacing:.18em; text-transform:uppercase; margin-bottom:12px;}
.hero-title {color:#FFFFFF!important; font-size:clamp(36px,5vw,58px);
 font-weight:850; letter-spacing:-.045em; line-height:1.08; margin:0;}
.hero-sub {color:#F3E8CE!important; font-size:clamp(17px,2vw,22px);
 font-weight:600; margin-top:14px;}
.hero-copy {color:#E0E7EF!important; font-size:15px; max-width:720px;
 margin:12px auto 0; line-height:1.75;}
.section-heading {font-size:25px; font-weight:800; color:var(--navy);
 margin:30px 0 14px; padding-bottom:10px; border-bottom:1px solid var(--line);}
.eyebrow {font-size:11px; font-weight:800; letter-spacing:.13em;
 text-transform:uppercase; color:#9A7A39; margin-bottom:5px;}

/* Cards */
.feature-card,.info-card,.document-card {
 background:var(--surface); border:1px solid var(--line); border-radius:18px;
 padding:22px; box-shadow:0 5px 18px rgba(20,36,58,.045);
 height:100%; transition:transform .18s ease,box-shadow .18s ease;
}
.feature-card:hover,.info-card:hover,.document-card:hover {
 transform:translateY(-3px); box-shadow:0 12px 28px rgba(20,36,58,.09);
}
.feature-icon {width:48px;height:48px;border-radius:14px;background:var(--gold-soft);
 display:flex;align-items:center;justify-content:center;font-size:24px;margin-bottom:14px;}
.feature-title {font-size:18px;font-weight:800;color:var(--navy);margin-bottom:7px;}
.feature-copy {font-size:14px;color:var(--muted);line-height:1.65;}
.info-card {border-left:4px solid var(--gold); margin:12px 0;}
.document-card {border-top:3px solid var(--gold); text-align:left; min-height:150px;}
.document-card .feature-icon {background:var(--blue-soft);}
.small-note {background:#F8F5EC;border:1px solid #E9DFC6;border-radius:12px;
 padding:13px 16px;color:#5F512F;font-size:13px;line-height:1.6;}

/* Navigation */
div[role="radiogroup"] {gap:7px!important; flex-wrap:wrap!important;}
div[role="radiogroup"] label {
 background:#FFFFFF!important; border:1px solid var(--line)!important;
 border-radius:11px!important; padding:9px 13px!important; margin:0!important;
 box-shadow:0 2px 5px rgba(20,36,58,.025);
}
div[role="radiogroup"] label p {color:var(--navy)!important;font-weight:700!important;}
div[role="radiogroup"] label:has(input:checked) {
 background:var(--navy)!important;border-color:var(--navy)!important;
}
div[role="radiogroup"] label:has(input:checked) p {color:#FFFFFF!important;}
div[role="radiogroup"] label > div:first-child {display:none!important;}

/* Inputs and select widgets: force light surfaces and dark readable text */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input {
 background:#FFFFFF!important;color:#172B43!important;
 -webkit-text-fill-color:#172B43!important;border:1px solid #C9D2DE!important;
 border-radius:10px!important;opacity:1!important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder {
 color:#78879A!important;-webkit-text-fill-color:#78879A!important;opacity:1!important;
}
[data-testid="stTextInput"] div[data-baseweb="input"],
[data-testid="stTextArea"] div[data-baseweb="textarea"],
[data-testid="stNumberInput"] div[data-baseweb="input"],
[data-testid="stDateInput"] div[data-baseweb="input"],
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
 background:#FFFFFF!important;border:1px solid #C9D2DE!important;border-radius:10px!important;
}
[data-testid="stTextInput"] div:focus-within,
[data-testid="stTextArea"] div:focus-within,
[data-testid="stNumberInput"] div:focus-within,
[data-testid="stDateInput"] div:focus-within,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
 border-color:var(--gold)!important;box-shadow:0 0 0 2px rgba(198,164,91,.15)!important;
}
[data-testid="stSelectbox"] div[data-baseweb="select"],
[data-testid="stSelectbox"] div[data-baseweb="select"] *,
[data-testid="stDateInput"] * {
 background-color:#FFFFFF!important;color:#172B43!important;
 -webkit-text-fill-color:#172B43!important;opacity:1!important;
}
[data-testid="stSelectbox"] svg,[data-testid="stDateInput"] svg {
 fill:#172B43!important;color:#172B43!important;
}
div[data-baseweb="popover"],div[data-baseweb="popover"] > div,
div[data-baseweb="menu"],div[data-baseweb="calendar"],
ul[role="listbox"] {background:#FFFFFF!important;}
div[data-baseweb="menu"] *,ul[role="listbox"] *,
li[role="option"],li[role="option"] * {
 color:#172B43!important;-webkit-text-fill-color:#172B43!important;
 background:#FFFFFF!important;
}
li[role="option"]:hover,li[role="option"][aria-selected="true"] {
 background:#F1F4F8!important;
}
[data-testid="stMultiSelect"] div[data-baseweb="select"] > div {
 background:#FFFFFF!important;color:#172B43!important;border-color:#C9D2DE!important;
}

/* Buttons */
.stButton button,.stDownloadButton button {
 border-radius:11px!important;min-height:44px!important;font-weight:750!important;
 transition:all .18s ease!important;
}
.stButton button {
 background:#FFFFFF!important;border:1px solid #C6A45B!important;
 color:#14243A!important;
}
.stButton button p,.stButton button span {color:#14243A!important;font-weight:750!important;}
.stButton button:hover {background:#F5EEDC!important;border-color:#A98942!important;}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"] {
 background:linear-gradient(120deg,#203A59,#14243A)!important;
 border:1px solid #14243A!important;color:#FFFFFF!important;
}
.stButton button[kind="primary"] p,.stButton button[kind="primary"] span,
.stButton button[data-testid="stBaseButton-primary"] p {color:#FFFFFF!important;}
.stDownloadButton button {
 background:linear-gradient(120deg,#D7BC7B,#C6A45B)!important;
 border:1px solid #B3924B!important;width:100%!important;
}
.stDownloadButton button p,.stDownloadButton button span {color:#172B43!important;font-weight:800!important;}
.stButton button:focus,.stDownloadButton button:focus {box-shadow:0 0 0 3px rgba(198,164,91,.25)!important;}

/* Alerts, expanders, chat */
[data-testid="stAlert"] {border-radius:12px!important;border:1px solid var(--line)!important;}
[data-testid="stAlert"],[data-testid="stAlert"] * {color:#24364B!important;}
[data-testid="stExpander"] details {
 background:#FFFFFF!important;border:1px solid var(--line)!important;border-radius:13px!important;
}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary * {
 color:var(--navy)!important;font-weight:750!important;
}
[data-testid="stExpander"] p,[data-testid="stExpander"] li {color:var(--ink)!important;line-height:1.7;}
[data-testid="stChatMessage"] {
 background:#FFFFFF!important;border:1px solid var(--line)!important;
 border-left:4px solid var(--gold)!important;border-radius:13px!important;padding:12px!important;
}
[data-testid="stChatMessage"] p,[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {color:var(--ink)!important;line-height:1.7;}
[data-testid="stChatInput"],[data-testid="stChatInput"] textarea {background:#FFFFFF!important;color:#172B43!important;}
[data-testid="stChatInput"] {border:1px solid var(--gold)!important;border-radius:13px!important;}
[data-testid="stChatInput"] textarea {-webkit-text-fill-color:#172B43!important;}
[data-testid="stBottom"],[data-testid="stBottom"] > div {background:var(--canvas)!important;}
.stApp .footer {
 background:var(--navy);border:1px solid var(--gold);border-radius:18px;
 padding:24px;text-align:center;margin-top:34px;
}
.footer-title {color:#E8D6AA!important;font-size:21px;font-weight:850;}
.footer-copy {color:#E6EBF1!important;font-size:13px;margin-top:5px;}
.preview {
 background:#FFFFFF;border:1px solid #D9DEE7;border-radius:12px;
 padding:24px 28px;box-shadow:0 5px 18px rgba(20,36,58,.06);
}
.preview h3 {text-align:center;color:#14243A!important;}
@media(max-width:768px) {
 .block-container {padding-left:1rem;padding-right:1rem;padding-top:.7rem;}
 .hero {padding:34px 16px;border-radius:18px;}
 .hero-title {font-size:36px!important;}
 .section-heading {font-size:21px;}
 .feature-card,.info-card,.document-card {padding:17px;}
 div[role="radiogroup"] label {padding:7px 9px!important;}
}
@media(prefers-reduced-motion:reduce) {
 *,*::before,*::after {transition:none!important;animation:none!important;scroll-behavior:auto!important;}
}
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)


# =========================================================
# COMMON HELPERS
# =========================================================
def html(block):
    st.markdown(block, unsafe_allow_html=True)


def section_title(title, eyebrow=None):
    if eyebrow:
        html(f'<div class="eyebrow">{escape(eyebrow)}</div>')
    html(f'<div class="section-heading">{title}</div>')


def feature_card(icon, title, description):
    html(
        '<div class="feature-card">'
        f'<div class="feature-icon">{icon}</div>'
        f'<div class="feature-title">{escape(title)}</div>'
        f'<div class="feature-copy">{escape(description)}</div>'
        '</div>'
    )


def info_card(title, text):
    html(
        '<div class="info-card">'
        f'<div class="feature-title">{escape(title)}</div>'
        f'<div class="feature-copy">{text}</div>'
        '</div>'
    )


def go_to(page_name):
    st.session_state.nav_page = page_name


def latin(value):
    swaps = {
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2026": "...",
        "\u2022": "-", "\u00a0": " ",
    }
    value = str(value)
    for old, new in swaps.items():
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


def page_hero(kicker, title, subtitle, copy):
    html(
        '<div class="hero">'
        f'<div class="hero-kicker">{escape(kicker)}</div>'
        f'<div class="hero-title">{title}</div>'
        f'<div class="hero-sub">{escape(subtitle)}</div>'
        f'<div class="hero-copy">{escape(copy)}</div>'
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
        "Prepare preliminary legal document drafts, explore basic Pakistani legal information, "
        "and ask questions in English, Urdu or Roman Urdu — all in one place."
    )

    section_title("A simpler way to get started", "YOUR LEGAL WORKSPACE")
    c1, c2, c3 = st.columns(3)
    with c1:
        feature_card("📄", "Document Drafting", "Create preliminary rent agreements, affidavits and legal notices.")
    with c2:
        feature_card("🤖", "AI Legal Assistant", "Ask general questions in English, Urdu or Roman Urdu.")
    with c3:
        feature_card("📚", "Legal Information", "Explore simple explanations of selected Pakistani laws and procedures.")

    section_title("Start with a service", "QUICK ACCESS")
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("Create a document  →", key="home_documents", type="primary", use_container_width=True):
            go_to("📄 Documents")
            st.rerun()
    with b2:
        if st.button("Ask the AI assistant  →", key="home_assistant", use_container_width=True):
            go_to("🤖 AI Assistant")
            st.rerun()
    with b3:
        if st.button("Explore legal information  →", key="home_legal", use_container_width=True):
            go_to("📚 Legal Information")
            st.rerun()

    section_title("How Lexora AI works", "THREE SIMPLE STEPS")
    s1, s2, s3 = st.columns(3)
    with s1:
        feature_card("01", "Choose", "Select the document type and preferred language.")
    with s2:
        feature_card("02", "Add details", "Complete the form with accurate information.")
    with s3:
        feature_card("03", "Review & download", "Preview your draft, download the PDF and seek legal review.")

    html(
        '<div class="small-note"><b>Important:</b> Lexora AI provides preliminary drafts and '
        'general legal information only. It is not a law firm and does not replace advice from '
        'a qualified Pakistani lawyer.</div>'
    )


# =========================================================
# DOCUMENT GENERATION
# =========================================================
def build_pdf(details, language, document_type):
    urdu = language == "اردو"
    pdf = FPDF(format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_title(f"Lexora AI - {document_type}")

    if urdu:
        font_path = Path(__file__).parent / "NotoNastaliqUrdu-Regular.ttf"
        if not font_path.exists():
            raise FileNotFoundError(
                "NotoNastaliqUrdu-Regular.ttf file app.py ke saath maujood nahi hai."
            )
        pdf.add_font("Noto", fname=str(font_path))
        try:
            pdf.set_text_shaping(
                use_shaping_engine=True, direction="rtl", script="arab", language="urd"
            )
        except Exception as exc:
            raise RuntimeError(
                "Urdu text shaping available nahi. requirements.txt mein fpdf2 aur uharfbuzz install karein."
            ) from exc

        titles = {
            "Rent Agreement": "کرایہ نامہ",
            "Affidavit": "حلف نامہ",
            "Legal Notice": "قانونی نوٹس",
        }
        pdf.set_font("Noto", size=19)
        pdf.multi_cell(180, 20, titles[document_type], align="R",
                       wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(198, 164, 91)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(7)
        pdf.set_font("Noto", size=13)
        for _, urdu_label, value in details:
            pdf.multi_cell(
                180, 19, f"{urdu_label}: {value}", align="R",
                wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT"
            )
            pdf.ln(2)
        pdf.ln(5)
        pdf.multi_cell(
            180, 18,
            "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ دستخط یا استعمال سے پہلے "
            "پاکستانی وکیل سے اس کا جائزہ ضرور کروائیں۔",
            align="R", wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT"
        )
        filename = f"LexoraAI_Urdu_{document_type.replace(' ', '_')}.pdf"
        download_label = "اردو PDF ڈاؤن لوڈ کریں"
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
        for english_label, _, value in details:
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(20, 36, 58)
            pdf.multi_cell(180, 7, latin(english_label) + ":",
                           new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", size=11)
            pdf.set_text_color(40, 52, 67)
            pdf.multi_cell(180, 7, latin(value), new_x="LMARGIN", new_y="NEXT")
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
        download_label = "Download English PDF"

    return bytes(pdf.output()), filename, download_label


def preview_document(document_type, language, details):
    if language == "اردو":
        title_map = {
            "Rent Agreement": "کرایہ نامہ",
            "Affidavit": "حلف نامہ",
            "Legal Notice": "قانونی نوٹس",
        }
        title = title_map[document_type]
        rows = "".join(
            f'<p dir="rtl" style="text-align:right;line-height:2.0;color:#24364B">'
            f'<b>{escape(ur_label)}:</b> {escape(str(value))}</p>'
            for _, ur_label, value in details
        )
    else:
        title = document_type.upper()
        rows = "".join(
            f'<p style="line-height:1.75;color:#24364B"><b>{escape(en_label)}:</b> '
            f'{escape(str(value))}</p>'
            for en_label, _, value in details
        )
    html(
        '<div class="preview">'
        f'<h3>{escape(title)}</h3><hr>{rows}'
        '<p style="font-size:12px;color:#667085;border-top:1px solid #E4E8EF;padding-top:12px">'
        'Preliminary draft — review with a qualified Pakistani lawyer before use.</p>'
        '</div>'
    )


def page_documents():
    page_hero(
        "DOCUMENT STUDIO",
        "📄 Create a Legal Document",
        "A structured starting point for your legal paperwork.",
        "Choose a document, select your language and complete the relevant details. "
        "Review the generated draft carefully before signing or using it."
    )

    # Document selection uses a clear, compact radio group.
    section_title("1. Choose your document", "DOCUMENT TYPE")
    type_labels = {
        "Rent Agreement": "🏠  Rent Agreement",
        "Affidavit": "📜  Affidavit",
        "Legal Notice": "⚖️  Legal Notice",
    }
    selected_label = st.radio(
        "Select document type",
        list(type_labels.values()),
        horizontal=True,
        label_visibility="collapsed",
        key="document_choice",
    )
    document = next(key for key, value in type_labels.items() if value == selected_label)

    section_title("2. Choose your language", "LANGUAGE")
    language = st.radio(
        "Select output language",
        ["English", "اردو"],
        horizontal=True,
        key="document_language",
    )
    urdu = language == "اردو"
    st.divider()

    details = []
    required_ok = False

    if document == "Rent Agreement":
        st.subheader("🏠 " + ("کرایہ نامہ کی تفصیلات" if urdu else "Rent agreement details"))
        a, b = st.columns(2)
        with a:
            landlord = st.text_input("مالک مکان کا پورا نام" if urdu else "Landlord full name")
            tenant = st.text_input("کرایہ دار کا پورا نام" if urdu else "Tenant full name")
            rent = st.number_input("ماہانہ کرایہ (PKR)" if urdu else "Monthly rent (PKR)", min_value=0, step=1000)
            payment = st.text_input("کرایہ ادا کرنے کی تاریخ" if urdu else "Monthly rent payment date")
            start_date = st.date_input("معاہدے کی تاریخ آغاز" if urdu else "Agreement start date")
        with b:
            address = st.text_area("جائیداد کا مکمل پتہ" if urdu else "Full property address", height=95)
            deposit = st.number_input("ضمانتی رقم (PKR)" if urdu else "Security deposit (PKR)", min_value=0, step=1000)
            duration = st.text_input("معاہدے کی مدت" if urdu else "Agreement duration")
            maintenance = st.text_area("مرمت اور دیکھ بھال کی ذمہ داری" if urdu else "Maintenance responsibilities", height=75)
        termination = st.text_area("معاہدہ ختم کرنے کی شرائط" if urdu else "Termination conditions")
        c, d = st.columns(2)
        with c:
            landlord_sign = st.text_input("مالک مکان کے دستخط" if urdu else "Landlord signature/name")
            witness1 = st.text_input("پہلے گواہ کا نام" if urdu else "First witness name")
        with d:
            tenant_sign = st.text_input("کرایہ دار کے دستخط" if urdu else "Tenant signature/name")
            witness2 = st.text_input("دوسرے گواہ کا نام" if urdu else "Second witness name")

        details = [
            ("Landlord", "مالک مکان", landlord),
            ("Tenant", "کرایہ دار", tenant),
            ("Property Address", "جائیداد کا پتہ", address),
            ("Monthly Rent", "ماہانہ کرایہ", f"{rent} روپے" if urdu else f"{rent} PKR"),
            ("Security Deposit", "ضمانتی رقم", f"{deposit} روپے" if urdu else f"{deposit} PKR"),
            ("Payment Date", "کرایہ ادا کرنے کی تاریخ", payment or "Not specified"),
            ("Duration", "معاہدے کی مدت", duration),
            ("Start Date", "تاریخ آغاز", str(start_date)),
            ("Maintenance", "مرمت اور دیکھ بھال", maintenance or "Not specified"),
            ("Termination Conditions", "معاہدہ ختم کرنے کی شرائط", termination or "Not specified"),
            ("Landlord Signature", "مالک مکان کے دستخط", landlord_sign or "________________"),
            ("Tenant Signature", "کرایہ دار کے دستخط", tenant_sign or "________________"),
            ("First Witness", "پہلا گواہ", witness1 or "________________"),
            ("Second Witness", "دوسرا گواہ", witness2 or "________________"),
        ]
        required_ok = bool(landlord.strip() and tenant.strip() and address.strip() and duration.strip() and rent > 0)

    elif document == "Affidavit":
        st.subheader("📜 " + ("حلف نامہ کی تفصیلات" if urdu else "Affidavit details"))
        a, b = st.columns(2)
        with a:
            applicant = st.text_input("درخواست گزار کا پورا نام" if urdu else "Applicant full name")
            father = st.text_input("والد کا نام" if urdu else "Father's name")
            cnic = st.text_input("شناختی کارڈ نمبر" if urdu else "CNIC number")
        with b:
            affidavit_address = st.text_area("مکمل پتہ" if urdu else "Complete address", height=95)
            affidavit_date = st.date_input("حلف نامے کی تاریخ" if urdu else "Affidavit date")
            applicant_sign = st.text_input("درخواست گزار کے دستخط" if urdu else "Applicant signature/name")
        statement = st.text_area("حلف نامے کا بیان" if urdu else "Affidavit statement", height=150)
        details = [
            ("Applicant Name", "درخواست گزار کا نام", applicant),
            ("Father's Name", "والد کا نام", father),
            ("CNIC Number", "شناختی کارڈ نمبر", cnic),
            ("Address", "پتہ", affidavit_address),
            ("Statement", "بیان", statement),
            ("Date", "تاریخ", str(affidavit_date)),
            ("Applicant Signature", "درخواست گزار کے دستخط", applicant_sign or "________________"),
        ]
        required_ok = bool(applicant.strip() and father.strip() and cnic.strip()
                           and affidavit_address.strip() and statement.strip())

    else:
        st.subheader("⚖️ " + ("قانونی نوٹس کی تفصیلات" if urdu else "Legal notice details"))
        a, b = st.columns(2)
        with a:
            sender = st.text_input("نوٹس بھیجنے والے کا پورا نام" if urdu else "Sender full name")
            sender_address = st.text_area("نوٹس بھیجنے والے کا پتہ" if urdu else "Sender address", height=90)
            receiver = st.text_input("نوٹس وصول کرنے والے کا پورا نام" if urdu else "Receiver full name")
            receiver_address = st.text_area("نوٹس وصول کرنے والے کا پتہ" if urdu else "Receiver address", height=90)
        with b:
            subject = st.text_input("قانونی نوٹس کا موضوع" if urdu else "Legal notice subject")
            reply_days = st.number_input("جواب دینے کے لیے دن" if urdu else "Days allowed for reply", min_value=1, step=1)
            notice_date = st.date_input("نوٹس کی تاریخ" if urdu else "Notice date")
            sender_sign = st.text_input("دستخط" if urdu else "Sender signature/name")
        notice_details = st.text_area("قانونی نوٹس کی مکمل تفصیلات" if urdu else "Full details of legal notice", height=160)
        details = [
            ("Sender Name", "نوٹس بھیجنے والے کا نام", sender),
            ("Sender Address", "نوٹس بھیجنے والے کا پتہ", sender_address),
            ("Receiver Name", "نوٹس وصول کرنے والے کا نام", receiver),
            ("Receiver Address", "نوٹس وصول کرنے والے کا پتہ", receiver_address),
            ("Subject", "موضوع", subject),
            ("Notice Details", "نوٹس کی تفصیلات", notice_details),
            ("Reply Period", "جواب دینے کی مدت", f"{reply_days} دن" if urdu else f"{reply_days} days"),
            ("Notice Date", "نوٹس کی تاریخ", str(notice_date)),
            ("Signature", "دستخط", sender_sign or "________________"),
        ]
        required_ok = bool(sender.strip() and sender_address.strip() and receiver.strip()
                           and receiver_address.strip() and subject.strip() and notice_details.strip())

    st.divider()
    st.caption("Fields marked by the form are checked before a PDF can be generated.")
    if st.button("✨ Generate Document / دستاویز تیار کریں", type="primary", use_container_width=True):
        if not required_ok:
            st.error("Please complete all required fields before generating the document.")
            st.session_state.pop("generated_document", None)
        else:
            try:
                with st.spinner("Preparing your document..."):
                    pdf_data, filename, download_label = build_pdf(details, language, document)
                st.session_state.generated_document = {
                    "data": pdf_data,
                    "filename": filename,
                    "download_label": download_label,
                    "details": details,
                    "language": language,
                    "document": document,
                }
                st.success("Your preliminary document draft is ready.")
            except Exception as error:
                st.error(f"PDF generation error: {error}")

    generated = st.session_state.get("generated_document")
    if generated:
        # Avoid displaying a previous document after changing the selected type/language.
        if generated["document"] == document and generated["language"] == language:
            section_title("3. Review your document", "DOCUMENT PREVIEW")
            preview_document(document, language, generated["details"])
            st.download_button(
                label=generated["download_label"],
                data=generated["data"],
                file_name=generated["filename"],
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.info("Your previous preview belongs to another document type or language. Generate again to create the current selection.")

    html(
        '<div class="small-note"><b>Legal reminder:</b> A generated draft is not automatically '
        'valid for every legal purpose. Requirements for stamp paper, attestation, witnesses, '
        'registration and court filing can vary. Ask a qualified Pakistani lawyer to review it.</div>'
    )


# =========================================================
# LEGAL INFORMATION
# =========================================================
LEGAL_SOURCE_NOTE = (
    "General information only. Laws may be amended. Check the current text on the official "
    "Pakistan Code website (pakistancode.gov.pk) or consult a qualified Pakistani lawyer."
)

LEGAL_TOPICS = [
    {
        "title": "Constitution of Pakistan (1973)",
        "keywords": "constitution fundamental rights principles policy parliament judiciary",
        "body": """
**What it is:** The Constitution is the supreme law of Pakistan. Other laws must be consistent with it.

**Topics to explore:**
- Fundamental Rights: Articles 8 to 28
- Principles of Policy: Articles 29 to 40
- Parliament, the Provinces and the Judiciary

**Why it matters:** Article 8 addresses laws inconsistent with Fundamental Rights. Read the full constitutional text before relying on a particular provision.
""",
    },
    {
        "title": "Fundamental Rights (Articles 8 to 28)",
        "keywords": "fundamental rights article 9 10 10a 14 15 16 17 18 19 19a 20 23 25 25a arrest fair trial equality speech education",
        "body": """
**Some commonly discussed Articles:**
- Article 8: laws inconsistent with Fundamental Rights
- Article 9: security of person
- Article 10: safeguards regarding arrest and detention
- Article 10A: fair trial and due process
- Article 14: dignity of man
- Article 15: freedom of movement
- Article 16: freedom of assembly
- Article 17: freedom of association
- Article 18: freedom of trade, business or profession
- Article 19: freedom of speech
- Article 19A: right to information
- Article 20: freedom of religion
- Article 23: right to property
- Article 25: equality of citizens
- Article 25A: right to education

**Note:** Rights may be subject to constitutional conditions and restrictions.
""",
    },
    {
        "title": "Pakistan Penal Code, 1860 (PPC)",
        "keywords": "ppc penal code offence crime punishment theft cheating cheque 302 379 420 489-f 506",
        "body": """
**What it is:** The Pakistan Penal Code defines many criminal offences and their punishments.

**Commonly mentioned provisions:**
- Section 302: punishment for qatl-i-amd
- Section 379: punishment for theft
- Section 420: cheating and dishonestly inducing delivery of property
- Section 489-F: dishonestly issuing a cheque
- Section 506: criminal intimidation

**Note:** Check the current amended text and the facts of the case.
""",
    },
    {
        "title": "Code of Criminal Procedure, 1898 (CrPC)",
        "keywords": "crpc criminal procedure fir 154 bail 497 498 arrest police investigation trial",
        "body": """
**What it is:** The CrPC sets out procedures for criminal cases, including reporting, investigation, arrest, bail and trial.

**Commonly mentioned provisions:**
- Section 154: information in cognizable cases / FIR
- Section 497: bail in non-bailable offences
- Section 498: powers relating to bail

**Note:** Bail depends on the facts, applicable law and the court's assessment.
""",
    },
    {
        "title": "Code of Civil Procedure, 1908 (CPC)",
        "keywords": "cpc civil procedure suit plaint written statement decree injunction stay order appeal section 9 section 80",
        "body": """
**What it is:** The CPC explains civil court procedure, from filing a suit to execution of a decree.

**Typical stages:** Plaint, written statement, framing of issues, evidence, arguments, judgment, decree and (where available) appeal or execution.

**Commonly mentioned provisions:**
- Section 9: jurisdiction of civil courts, subject to legal bars
- Section 80: notice before certain suits against Government
- Order VII: plaint
- Order VIII: written statement
- Order XXXIX: temporary injunctions
""",
    },
    {
        "title": "Family Laws",
        "keywords": "family law marriage nikah divorce talaq khula custody guardian maintenance family court mflo",
        "body": """
**Some relevant laws:**
- Muslim Family Laws Ordinance, 1961
- Family Courts Act, 1964
- Dissolution of Muslim Marriages Act, 1939
- Guardians and Wards Act, 1890

**Note:** Applicable law and procedure may depend on the parties, facts and province. Obtain case-specific legal advice.
""",
    },
    {
        "title": "Basic Legal Procedures",
        "keywords": "procedure fir legal notice complaint civil suit family court affidavit oath commissioner steps",
        "body": """
**FIR:** For information about a cognizable offence, approach the relevant police station. If registration is refused, legal remedies may be available through senior police officers or the competent court.

**Legal notice:** State the relevant facts, the demand and any response period. Keep reliable proof of sending and delivery.

**Civil suit:** A plaint is filed before a court with jurisdiction, subject to applicable court fees and procedural rules.

**Affidavit:** State facts truthfully and follow the attestation requirements of the authority where it will be used.

**Remember:** Procedure, fees and stamp paper requirements can vary by province and case.
""",
    },
]


def page_legal_info():
    page_hero(
        "LEGAL KNOWLEDGE",
        "📚 Pakistani Legal Information",
        "Understand common legal topics in simpler language.",
        "Browse introductory notes about selected Pakistani laws and procedures. "
        "Use official legal texts for verification."
    )
    st.caption(LEGAL_SOURCE_NOTE)
    query = st.text_input(
        "Search legal topics",
        placeholder="Try: bail, FIR, khula, Article 10",
        key="legal_search",
    ).strip().lower()

    shown = 0
    for topic in LEGAL_TOPICS:
        searchable = (topic["title"] + " " + topic["keywords"] + " " + topic["body"]).lower()
        if query and query not in searchable:
            continue
        shown += 1
        with st.expander(topic["title"], expanded=bool(query)):
            st.markdown(topic["body"])
    if shown == 0:
        st.warning("No topic matched your search. Try a different keyword.")
    st.info(LEGAL_SOURCE_NOTE)


# =========================================================
# FAQ
# =========================================================
FAQS = [
    ("What is a legal notice?", "A legal notice is a formal written communication that informs another person of a claim, demand or intended legal action. The need for a notice and the appropriate response period depend on the matter and applicable law."),
    ("What is an affidavit?", "An affidavit is a written statement of facts made on oath or affirmation. It may need attestation by an authorised person, depending on where it will be used."),
    ("What is a rent agreement?", "A rent agreement records the terms between landlord and tenant. It commonly includes names, property address, rent, security deposit, duration, payment date, maintenance duties and termination conditions."),
    ("What is an FIR?", "FIR stands for First Information Report. It is the police record of information relating to a cognizable offence, dealt with under section 154 of the Code of Criminal Procedure."),
    ("What is bail?", "Bail is the release of an accused person from custody subject to legal conditions while proceedings continue. The relevant court decides the matter under applicable law."),
    ("How do I write an application?", "A simple application usually includes the date, recipient, subject, respectful greeting, clear explanation of the issue, requested action and the applicant's contact details."),
    ("What is Khula?", "Khula is a legal process through which a wife may seek dissolution of marriage. The applicable law and procedure should be discussed with a qualified family lawyer."),
    ("Can I use a Lexora AI document directly in court?", "Do not assume that a generated draft is ready for court use. Have it reviewed and adapted by a qualified Pakistani lawyer for the specific purpose."),
    ("Does Lexora AI provide legal advice?", "No. It provides general legal information and preliminary document drafts. It does not replace a lawyer."),
    ("Can I create a document in Urdu?", "Yes. Choose Urdu on the Documents page. Urdu PDF generation requires the supplied Noto Nastaliq font file and compatible PDF dependencies."),
    ("Which languages can I use with the AI Assistant?", "You can ask questions in English, Urdu or Roman Urdu."),
]


def page_faq():
    page_hero(
        "HELP CENTRE",
        "❓ Frequently Asked Questions",
        "Quick answers to common document and legal-information questions.",
        "Search the questions below. For advice about your own legal matter, consult a qualified lawyer."
    )
    query = st.text_input("Search FAQs", placeholder="Try: bail, affidavit, rent", key="faq_search").strip().lower()
    shown = 0
    for question, answer in FAQS:
        if query and query not in (question + " " + answer).lower():
            continue
        shown += 1
        with st.expander(question, expanded=bool(query)):
            st.write(answer)
    if shown == 0:
        st.warning("No FAQ matched your search. Try another word or ask the AI Assistant.")


# =========================================================
# ABOUT + FOOTER
# =========================================================
def page_about():
    page_hero(
        "ABOUT THE PLATFORM",
        "ℹ️ About Lexora AI",
        "A student-built legal technology project focused on Pakistan.",
        "Lexora AI brings preliminary document drafting, introductory legal information "
        "and an AI question-answering interface into one simple workspace."
    )
    info_card(
        "Our purpose",
        "Lexora AI is designed to help users prepare preliminary legal document drafts "
        "in English and Urdu, understand basic legal terms and find general information."
    )
    info_card(
        "What the platform offers",
        "• Rent agreement, affidavit and legal notice drafts<br>"
        "• English and Urdu PDF generation<br>"
        "• AI assistant for English, Urdu and Roman Urdu questions<br>"
        "• Introductory legal information and searchable FAQs"
    )
    info_card(
        "Responsible use",
        "AI-generated information can be incomplete or incorrect. The platform is not a "
        "law firm and does not create a lawyer-client relationship. Consult a qualified "
        "Pakistani lawyer before taking legal action or signing a document."
    )


def page_footer():
    st.divider()
    st.warning(
        "Legal disclaimer: Lexora AI creates preliminary document drafts and provides "
        "general information only. It does not provide legal advice. Have documents "
        "reviewed by a qualified Pakistani lawyer before signing or use."
    )
    html(
        '<div class="footer">'
        '<div class="footer-title">⚖️ Lexora AI</div>'
        '<div class="footer-copy">Pakistan Legal Document Platform</div>'
        '<div class="footer-copy">English • اردو</div>'
        '<div class="footer-copy">University Project • 2026</div>'
        '</div>'
    )


# =========================================================
# GROQ AI ASSISTANT
# =========================================================
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are Lexora AI, a helpful assistant for Pakistani legal documents and basic legal information.

LANGUAGE
- Reply in the same language the user writes in: English, Urdu or Roman Urdu.
- Use simple words and explain legal terms clearly.

SCOPE
- Keep answers relevant to Pakistan unless the user asks otherwise.
- You may explain general concepts and document structure.
- Never claim to be a lawyer or give a final legal opinion.

ANSWER FORMAT
- Give a short answer first.
- Then provide key points and practical next steps.
- End with one brief reminder about what a qualified lawyer should verify.

STRICT RULES
1. Never invent laws, sections, articles, citations or judgments.
2. Mention a section/article only when highly certain; otherwise say it needs verification.
3. If you do not know, say so clearly.
4. Do not promise a legal outcome.
5. For arrest, criminal cases, property disputes, custody or major financial matters, recommend prompt advice from a qualified Pakistani lawyer.
6. Encourage verification against current official legal texts, including pakistancode.gov.pk.
"""


def get_lexora_answer(messages):
    response = None
    try:
        api_key = st.secrets["GROQ_API_KEY"]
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
            timeout=90,
        )
        response.raise_for_status()
        result = response.json()
        answer = result["choices"][0]["message"]["content"]
        if not answer or not answer.strip():
            return None, "AI response empty hai. Dobara try karein."
        return answer.strip(), None
    except KeyError:
        return None, "GROQ_API_KEY Streamlit Secrets mein available nahi hai."
    except requests.exceptions.Timeout:
        return None, "Request timeout. Internet check karke dobara try karein."
    except requests.exceptions.HTTPError:
        try:
            error_message = response.json().get("error", {}).get("message", response.text[:500])
        except Exception:
            error_message = response.text[:500] if response is not None else "Unknown API error"
        return None, f"Groq API Error: {error_message}"
    except requests.exceptions.RequestException as error:
        return None, f"Connection error: {error}"
    except Exception as error:
        return None, f"Unexpected error: {error}"


def chat_as_text(chat):
    lines = []
    for message in chat:
        who = "You" if message["role"] == "user" else "Lexora AI"
        lines.append(f"{who}:\n{message['content']}\n")
    lines.append(
        "Disclaimer: AI-generated information is not a substitute for professional legal advice."
    )
    return "\n".join(lines)


def start_new_chat():
    current = st.session_state.get("lexora_chat", [])
    if current:
        title = current[0]["content"].strip().replace("\n", " ")[:40]
        st.session_state.setdefault("lexora_archive", []).append({
            "title": title or "Chat",
            "messages": list(current),
        })
    st.session_state.lexora_chat = []
    st.session_state.lexora_pending = None


def load_old_chat(index):
    archive = st.session_state.get("lexora_archive", [])
    if 0 <= index < len(archive):
        st.session_state.lexora_chat = list(archive[index]["messages"])
        st.session_state.lexora_pending = None


def page_chat():
    if "lexora_chat" not in st.session_state:
        st.session_state.lexora_chat = []
    if "lexora_pending" not in st.session_state:
        st.session_state.lexora_pending = None
    if "lexora_archive" not in st.session_state:
        st.session_state.lexora_archive = []

    page_hero(
        "LEXORA AI ASSISTANT",
        "🤖 Your Legal AI Assistant",
        "Ask in English, Urdu or Roman Urdu.",
        "Get general explanations about Pakistani legal concepts and document drafting. "
        "Avoid sharing passwords, CNIC images or other unnecessary sensitive information."
    )

    left, right = st.columns([1, 1])
    with left:
        st.button("＋ New Chat", key="chat_new", on_click=start_new_chat, use_container_width=True)
    with right:
        if st.button("Clear Current Chat", key="chat_clear", use_container_width=True):
            st.session_state.lexora_chat = []
            st.session_state.lexora_pending = None
            st.rerun()

    if st.session_state.lexora_archive:
        with st.expander("Previous conversations"):
            labels = [
                f"{i + 1}. {item['title']}"
                for i, item in enumerate(st.session_state.lexora_archive)
            ]
            selected = st.selectbox("Choose a previous chat", range(len(labels)),
                                    format_func=lambda i: labels[i], key="old_chat_choice")
            if st.button("Load selected chat", key="load_old_chat"):
                load_old_chat(selected)
                st.rerun()

    if st.session_state.lexora_chat:
        st.download_button(
            "⬇️ Download this conversation",
            data=chat_as_text(st.session_state.lexora_chat),
            file_name="LexoraAI_Chat.txt",
            mime="text/plain",
            use_container_width=True,
        )

    for message in st.session_state.lexora_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Process pending input once. Save the assistant answer only on success.
    if st.session_state.lexora_pending:
        prompt = st.session_state.lexora_pending
        st.session_state.lexora_pending = None
        st.session_state.lexora_chat.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Lexora AI is preparing a response..."):
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                messages += st.session_state.lexora_chat
                answer, error = get_lexora_answer(messages)
                if error:
                    st.error(error)
                else:
                    st.markdown(answer)
                    st.session_state.lexora_chat.append(
                        {"role": "assistant", "content": answer}
                    )

    prompt = st.chat_input("Write your question here... / اپنا سوال لکھیں")
    if prompt:
        st.session_state.lexora_pending = prompt
        st.rerun()

    html(
        '<div class="small-note">Lexora AI provides general information, not legal advice. '
        'For urgent or case-specific matters, contact a qualified Pakistani lawyer.</div>'
    )


# =========================================================
# MAIN APPLICATION ROUTER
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

page_footer()
