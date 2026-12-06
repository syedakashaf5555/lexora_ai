import requests
import streamlit as st
from fpdf import FPDF
from pathlib import Path

# =====================================================
# PAGE SETTINGS
# =====================================================
st.set_page_config(
    page_title="Lexora AI | Pakistan Legal Documents",
    page_icon="⚖️",
    layout="wide"
)

PAGES = [
    "🏠 Home",
    "📄 Documents",
    "🤖 AI Assistant",
    "📚 Legal Info",
    "❓ FAQ",
    "ℹ️ About",
]

if "nav_page" not in st.session_state:
    st.session_state.nav_page = PAGES[0]

# =====================================================
# NAVY BLUE + WHITE THEME
# =====================================================
STYLE = """
<style>
:root {
    --navy: #14213D;
    --navy-dark: #0B1730;
    --navy-mid: #243B64;
    --blue-light: #EAF1FB;
    --page: #F4F6FB;
    --white: #FFFFFF;
    --text: #14213D;
    --muted: #53627A;
    --line: #D5DEEB;
}
.stApp {
    background: var(--page) !important;
    color: var(--text) !important;
}
[data-testid="stHeader"] { background: transparent !important; }
footer { visibility: hidden; }
.block-container {
    max-width: 1180px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}
.stApp, .stApp p, .stApp li, .stApp label,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
[data-testid="stMarkdownContainer"] {
    color: var(--text);
}
.stApp a { color: #244F91 !important; }
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * { color: var(--muted) !important; }
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] * {
    color: var(--text) !important;
    font-weight: 700 !important;
}
hr { border-color: var(--line) !important; }

/* Main hero */
.hero {
    background: linear-gradient(135deg, #0B1730 0%, #243B64 100%);
    border: 2px solid #AFC3E3;
    border-radius: 22px;
    padding: 48px 22px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 12px 28px rgba(20, 33, 61, .16);
}
.hero-title {
    color: #FFFFFF !important;
    font-size: clamp(32px, 5vw, 52px);
    font-weight: 850;
    line-height: 1.15;
    margin-bottom: 10px;
}
.hero-sub {
    color: #EAF1FB !important;
    font-size: 21px;
    font-weight: 650;
}
.hero-text {
    color: #D5E2F5 !important;
    font-size: 16px;
    margin-top: 9px;
}
.section-title {
    color: var(--navy) !important;
    font-size: 25px;
    font-weight: 800;
    margin: 34px 0 16px;
    padding-bottom: 7px;
    border-bottom: 3px solid #8EA9D1;
    display: inline-block;
}

/* Cards */
.card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-top: 5px solid var(--navy);
    border-radius: 16px;
    padding: 22px 14px;
    text-align: center;
    min-height: 190px;
    margin-bottom: 16px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    box-shadow: 0 5px 15px rgba(20, 33, 61, .07);
}
.card-icon {
    width: 54px;
    height: 54px;
    border-radius: 50%;
    background: var(--blue-light);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    margin-bottom: 10px;
}
.card-title {
    color: var(--navy) !important;
    font-size: 19px;
    font-weight: 800;
}
.card-ur {
    color: #34527F !important;
    font-size: 18px;
    font-weight: 700;
    margin: 3px 0;
}
.card-text {
    color: var(--muted) !important;
    font-size: 15px;
    line-height: 1.55;
    margin-top: 5px;
}
.info-card, .chat-info {
    background: #FFFFFF;
    padding: 21px;
    border-radius: 14px;
    border-left: 6px solid var(--navy);
    box-shadow: 0 4px 12px rgba(20, 33, 61, .07);
    margin: 16px 0;
}
.info-title, .chat-info-title {
    color: var(--navy) !important;
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 6px;
}
.info-text, .chat-info-text {
    color: #35445E !important;
    font-size: 16px;
    line-height: 1.7;
}

/* Inputs */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input {
    background: #FFFFFF !important;
    color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important;
    border-radius: 9px !important;
}
[data-testid="stTextInput"] div[data-baseweb="input"],
[data-testid="stTextArea"] div[data-baseweb="textarea"],
[data-testid="stNumberInput"] div[data-baseweb="input"],
[data-testid="stDateInput"] div[data-baseweb="input"],
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1.5px solid #B9C9E0 !important;
    border-radius: 10px !important;
}
input::placeholder, textarea::placeholder {
    color: #77869D !important;
    -webkit-text-fill-color: #77869D !important;
}
[data-testid="stSelectbox"] *,
[data-testid="stDateInput"] * {
    color: var(--text) !important;
}
[data-testid="stNumberInput"] button {
    background: var(--blue-light) !important;
    color: var(--navy) !important;
}
[data-testid="stNumberInput"] button svg {
    fill: var(--navy) !important;
}

/* Buttons */
.stButton button, [data-testid="stButton"] button {
    width: 100%;
    min-height: 45px;
    border-radius: 11px !important;
    background: #FFFFFF !important;
    border: 1.5px solid var(--navy) !important;
    box-shadow: 0 2px 6px rgba(20, 33, 61, .07);
}
.stButton button p, .stButton button span,
[data-testid="stButton"] button p,
[data-testid="stButton"] button span {
    color: var(--navy) !important;
    font-weight: 750 !important;
}
.stButton button:hover,
[data-testid="stButton"] button:hover {
    background: var(--blue-light) !important;
    border-color: #34527F !important;
}
.stButton button[kind="primary"],
[data-testid="stButton"] button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"],
[data-testid="stButton"] button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #243B64, #0B1730) !important;
    border: 1px solid #0B1730 !important;
}
.stButton button[kind="primary"] p,
.stButton button[kind="primary"] span,
[data-testid="stButton"] button[kind="primary"] p,
[data-testid="stButton"] button[kind="primary"] span,
.stButton button[data-testid="stBaseButton-primary"] p,
.stButton button[data-testid="stBaseButton-primary"] span {
    color: #FFFFFF !important;
}
.stDownloadButton button {
    width: 100%;
    min-height: 45px;
    border-radius: 11px !important;
    background: var(--navy) !important;
    border: 1px solid var(--navy) !important;
}
.stDownloadButton button p, .stDownloadButton button span {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Alerts, expanders and chat */
[data-testid="stAlert"] {
    background: #EAF1FB !important;
    border: 1px solid #B9C9E0 !important;
    border-radius: 11px !important;
}
[data-testid="stAlert"], [data-testid="stAlert"] * {
    color: var(--navy) !important;
}
[data-testid="stExpander"] details {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-left: 5px solid var(--navy) !important;
    border-radius: 11px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: var(--navy) !important;
    font-weight: 700 !important;
}
[data-testid="stExpander"] p,
[data-testid="stExpander"] li { color: #35445E !important; line-height: 1.7; }
.chat-header {
    background: linear-gradient(135deg, #0B1730, #243B64);
    border: 2px solid #AFC3E3;
    padding: 25px 15px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 20px;
}
.chat-title {
    color: #FFFFFF !important;
    font-size: clamp(24px, 5vw, 34px);
    font-weight: 850;
}
.chat-sub { color: #EAF1FB !important; font-size: 15px; margin-top: 8px; }
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-left: 5px solid var(--navy) !important;
    border-radius: 13px !important;
    padding: 12px !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span { color: var(--text) !important; }
[data-testid="stBottom"], [data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] { background: var(--page) !important; }
[data-testid="stChatInput"],
[data-testid="stChatInput"] div[data-baseweb="textarea"] {
    background: #FFFFFF !important;
    border: 1.5px solid #AFC3E3 !important;
    border-radius: 12px !important;
}
[data-testid="stChatInput"] textarea {
    color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important;
}
[data-testid="stChatInputSubmitButton"],
[data-testid="stChatInput"] button {
    background: var(--navy) !important;
}
[data-testid="stChatInputSubmitButton"] svg,
[data-testid="stChatInput"] button svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}
pre, [data-testid="stCode"] {
    background: #EAF1FB !important;
    border: 1px solid var(--line) !important;
}
.footer {
    background: linear-gradient(135deg, #0B1730, #243B64);
    border: 1px solid #AFC3E3;
    padding: 23px;
    border-radius: 15px;
    text-align: center;
    margin-top: 32px;
}
.footer-title { color: #FFFFFF !important; font-size: 22px; font-weight: 800; }
.footer-text { color: #EAF1FB !important; font-size: 15px; margin-top: 4px; }
@media (max-width: 768px) {
    .hero { padding: 30px 14px; }
    .hero-title { font-size: 34px; }
    .chat-header { padding: 18px 10px; }
    .stApp input, .stApp textarea { font-size: 16px !important; }
    [data-testid="stMarkdownContainer"] p { overflow-wrap: anywhere; }
}
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)

# =====================================================
# HELPERS
# =====================================================
def html(block):
    st.markdown(block, unsafe_allow_html=True)

def section_title(title):
    html(f'<div class="section-title">{title}</div>')

def card(icon, title, description, urdu=""):
    urdu_html = f'<div class="card-ur">{urdu}</div>' if urdu else ""
    html(
        f'<div class="card"><div class="card-icon">{icon}</div>'
        f'<div class="card-title">{title}</div>{urdu_html}'
        f'<div class="card-text">{description}</div></div>'
    )

def info_card(title, description):
    html(
        f'<div class="info-card"><div class="info-title">{title}</div>'
        f'<div class="info-text">{description}</div></div>'
    )

def go_to(page):
    st.session_state.nav_page = page

def latin(value):
    replacements = {
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2026": "..."
    }
    value = str(value)
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value.encode("latin-1", "replace").decode("latin-1")

def render_nav():
    columns = st.columns(len(PAGES))
    for i, (column, page) in enumerate(zip(columns, PAGES)):
        with column:
            st.button(
                page, key=f"nav_{i}",
                type="primary" if page == st.session_state.nav_page else "secondary",
                on_click=go_to, args=(page,)
            )

def page_footer():
    st.warning(
        "Legal Disclaimer: Lexora AI creates preliminary document drafts only. "
        "It does not provide legal advice. Have every document reviewed by a "
        "qualified Pakistani lawyer before signing or use."
    )
    html("""
    <div class="footer">
        <div class="footer-title">⚖️ Lexora AI</div>
        <div class="footer-text">Pakistan Legal Document Generator</div>
        <div class="footer-text">English | اردو</div>
        <div class="footer-text">University Project - 2026</div>
    </div>
    """)

# =====================================================
# HOME
# =====================================================
def page_home():
    html("""
    <div class="hero">
        <div class="hero-title">⚖️ Lexora AI</div>
        <div class="hero-sub">Pakistan Legal Document Generator</div>
        <div class="hero-text">Create preliminary legal document drafts in English and Urdu.</div>
    </div>
    """)
    section_title("Our Legal Documents | ہماری قانونی دستاویزات")
    c1, c2, c3 = st.columns(3)
    with c1: card("🏠", "Rent Agreement", "Prepare rental agreement drafts.", "کرایہ نامہ")
    with c2: card("📄", "Affidavit", "Prepare affidavit drafts.", "حلف نامہ")
    with c3: card("⚖️", "Legal Notice", "Prepare legal notice drafts.", "قانونی نوٹس")

    section_title("Start Here | یہاں سے شروع کریں")
    b1, b2, b3 = st.columns(3)
    with b1:
        st.button("📄 Create a Document", key="home_docs", on_click=go_to, args=("📄 Documents",))
    with b2:
        st.button("🤖 Ask the AI Assistant", key="home_chat", on_click=go_to, args=("🤖 AI Assistant",))
    with b3:
        st.button("📚 Read Legal Information", key="home_info", on_click=go_to, args=("📚 Legal Info",))

    section_title("How It Works")
    s1, s2, s3 = st.columns(3)
    with s1: card("1️⃣", "Choose", "Select the document you need, in English or Urdu.")
    with s2: card("2️⃣", "Fill In", "Enter the details. Required fields are checked.")
    with s3: card("3️⃣", "Download", "Download a PDF draft for review by a lawyer.")

    section_title("What You Can Do on Lexora AI")
    f1, f2, f3 = st.columns(3)
    with f1: card("🤖", "AI Assistant", "Ask questions in Urdu, Roman Urdu or English.")
    with f2: card("📚", "Legal Information", "Explore simple guides to Pakistani laws.")
    with f3: card("❓", "FAQs", "Find quick answers to common legal questions.")
    st.info("Start with the Documents page or ask the AI Assistant. This platform provides preliminary drafts and general information, not legal advice.")

# =====================================================
# PDF DOCUMENT GENERATOR
# =====================================================
def page_documents():
    section_title("Create Your Legal Document | اپنی قانونی دستاویز بنائیں")
    language = st.selectbox("Select Language / زبان منتخب کریں", ["English", "اردو"])
    urdu = language == "اردو"

    if urdu:
        document = st.selectbox("دستاویز منتخب کریں", ["کرایہ نامہ", "حلف نامہ", "قانونی نوٹس"])
        is_rent = document == "کرایہ نامہ"
        is_affidavit = document == "حلف نامہ"
    else:
        document = st.selectbox("Select Document", ["Rent Agreement", "Affidavit", "Legal Notice"])
        is_rent = document == "Rent Agreement"
        is_affidavit = document == "Affidavit"

    st.divider()
    details = []
    required_ok = False

    if is_rent:
        st.header("🏠 کرایہ نامہ" if urdu else "🏠 Rent Agreement")
        if urdu:
            landlord = st.text_input("مالک مکان کا پورا نام")
            tenant = st.text_input("کرایہ دار کا پورا نام")
            address = st.text_area("جائیداد کا پتہ")
            rent = st.number_input("ماہانہ کرایہ", min_value=0, step=1000)
            deposit = st.number_input("ضمانتی رقم", min_value=0, step=1000)
            payment = st.text_input("کرایہ ادا کرنے کی تاریخ")
            duration = st.text_input("معاہدے کی مدت")
            maintenance = st.text_area("مرمت اور دیکھ بھال کی ذمہ داری")
            termination = st.text_area("معاہدہ ختم کرنے کی شرائط")
            landlord_sign = st.text_input("مالک مکان کے دستخط")
            tenant_sign = st.text_input("کرایہ دار کے دستخط")
            witness1 = st.text_input("پہلے گواہ کا نام")
            witness2 = st.text_input("دوسرے گواہ کا نام")
            start_date = st.date_input("معاہدے کی تاریخ آغاز")
            button_label = "اردو کرایہ نامہ تیار کریں"
        else:
            landlord = st.text_input("Landlord Full Name")
            tenant = st.text_input("Tenant Full Name")
            address = st.text_area("Property Address")
            rent = st.number_input("Monthly Rent (PKR)", min_value=0, step=1000)
            deposit = st.number_input("Security Deposit (PKR)", min_value=0, step=1000)
            payment = st.text_input("Monthly Rent Payment Date")
            duration = st.text_input("Agreement Duration")
            maintenance = st.text_area("Maintenance Responsibilities")
            termination = st.text_area("Termination Conditions")
            landlord_sign = st.text_input("Landlord Signature")
            tenant_sign = st.text_input("Tenant Signature")
            witness1 = st.text_input("First Witness Name")
            witness2 = st.text_input("Second Witness Name")
            start_date = st.date_input("Agreement Start Date")
            button_label = "Generate Rent Agreement"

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

    elif is_affidavit:
        st.header("📄 حلف نامہ تیار کریں" if urdu else "📄 Affidavit Generator")
        if urdu:
            applicant = st.text_input("درخواست گزار کا پورا نام")
            father = st.text_input("والد کا نام")
            cnic = st.text_input("شناختی کارڈ نمبر")
            affidavit_address = st.text_area("مکمل پتہ")
            statement = st.text_area("حلف نامے کا بیان")
            applicant_sign = st.text_input("درخواست گزار کے دستخط")
            affidavit_date = st.date_input("حلف نامے کی تاریخ")
            button_label = "اردو حلف نامہ تیار کریں"
        else:
            applicant = st.text_input("Applicant Full Name")
            father = st.text_input("Father's Name")
            cnic = st.text_input("CNIC Number")
            affidavit_address = st.text_area("Complete Address")
            statement = st.text_area("Affidavit Statement")
            applicant_sign = st.text_input("Applicant Signature")
            affidavit_date = st.date_input("Affidavit Date")
            button_label = "Generate English Affidavit"

        details = [
            ("Applicant Name", "درخواست گزار کا نام", applicant),
            ("Father's Name", "والد کا نام", father),
            ("CNIC Number", "شناختی کارڈ نمبر", cnic),
            ("Address", "پتہ", affidavit_address),
            ("Statement", "بیان", statement),
            ("Date", "تاریخ", str(affidavit_date)),
            ("Applicant Signature", "درخواست گزار کے دستخط", applicant_sign or "________________"),
        ]
        required_ok = bool(applicant.strip() and father.strip() and cnic.strip() and affidavit_address.strip() and statement.strip())

    else:
        st.header("⚖️ قانونی نوٹس تیار کریں" if urdu else "⚖️ Legal Notice Generator")
        if urdu:
            sender = st.text_input("نوٹس بھیجنے والے کا پورا نام")
            sender_address = st.text_area("نوٹس بھیجنے والے کا پتہ")
            receiver = st.text_input("نوٹس وصول کرنے والے کا پورا نام")
            receiver_address = st.text_area("نوٹس وصول کرنے والے کا پتہ")
            subject = st.text_input("قانونی نوٹس کا موضوع")
            notice_details = st.text_area("قانونی نوٹس کی مکمل تفصیلات")
            reply_days = st.number_input("جواب دینے کے لیے دن", min_value=1, step=1)
            notice_date = st.date_input("نوٹس کی تاریخ")
            sender_sign = st.text_input("دستخط")
            button_label = "اردو قانونی نوٹس تیار کریں"
        else:
            sender = st.text_input("Sender Full Name")
            sender_address = st.text_area("Sender Address")
            receiver = st.text_input("Receiver Full Name")
            receiver_address = st.text_area("Receiver Address")
            subject = st.text_input("Legal Notice Subject")
            notice_details = st.text_area("Full Details of Legal Notice")
            reply_days = st.number_input("Days Allowed for Reply", min_value=1, step=1)
            notice_date = st.date_input("Notice Date")
            sender_sign = st.text_input("Sender Signature")
            button_label = "Generate Legal Notice"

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
        required_ok = bool(sender.strip() and sender_address.strip() and receiver.strip() and receiver_address.strip() and subject.strip() and notice_details.strip())

    st.divider()
    if not st.button(button_label, key="generate_pdf", type="primary"):
        return
    if not required_ok:
        st.error("تمام ضروری معلومات درج کریں۔" if urdu else "Please fill in all required fields.")
        return

    try:
        pdf = FPDF(format="A4")
        pdf.set_margins(15, 15, 15)
        pdf.set_auto_page_break(auto=True, margin=20)
        pdf.add_page()

        if urdu:
            font_path = Path(__file__).parent / "NotoNastaliqUrdu-Regular.ttf"
            if not font_path.exists():
                st.error("NotoNastaliqUrdu-Regular.ttf file not found next to app.py.")
                return
            pdf.add_font("Noto", fname=str(font_path))
            pdf.set_text_shaping(use_shaping_engine=True, direction="rtl", script="arab", language="urd")
            if is_rent:
                title, filename = "کرایہ نامہ", "LexoraAI_Urdu_Rent_Agreement.pdf"
            elif is_affidavit:
                title, filename = "حلف نامہ", "LexoraAI_Urdu_Affidavit.pdf"
            else:
                title, filename = "قانونی نوٹس", "LexoraAI_Urdu_Legal_Notice.pdf"

            pdf.set_font("Noto", size=18)
            pdf.multi_cell(180, 20, title, align="R", wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT")
            pdf.set_draw_color(20, 33, 61)
            pdf.line(15, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(5)
            pdf.set_font("Noto", size=13)
            for _, urdu_label, value in details:
                pdf.multi_cell(180, 20, f"{urdu_label}: {value}", align="R", wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT")
                pdf.ln(2)
            pdf.ln(5)
            pdf.multi_cell(
                180, 20,
                "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ دستخط یا استعمال سے پہلے پاکستانی وکیل سے اس کا جائزہ ضرور کروائیں۔",
                align="R", wrapmode="CHAR", new_x="LMARGIN", new_y="NEXT"
            )
            download_label = "اردو PDF ڈاؤن لوڈ کریں"
        else:
            if is_rent:
                title, filename = "RENT AGREEMENT", "LexoraAI_English_Rent_Agreement.pdf"
            elif is_affidavit:
                title, filename = "AFFIDAVIT", "LexoraAI_English_Affidavit.pdf"
            else:
                title, filename = "LEGAL NOTICE", "LexoraAI_English_Legal_Notice.pdf"

            pdf.set_font("Helvetica", "B", 18)
            pdf.multi_cell(180, 12, title, align="C", new_x="LMARGIN", new_y="NEXT")
            pdf.set_draw_color(20, 33, 61)
            pdf.line(15, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(5)
            for english_label, _, value in details:
                pdf.set_font("Helvetica", "B", 11)
                pdf.multi_cell(180, 7, latin(english_label) + ":", new_x="LMARGIN", new_y="NEXT")
                pdf.set_font("Helvetica", size=11)
                pdf.multi_cell(180, 7, latin(value), new_x="LMARGIN", new_y="NEXT")
                pdf.ln(2)
            pdf.ln(5)
            pdf.set_font("Helvetica", size=10)
            pdf.multi_cell(
                180, 7,
                "Important: This is a preliminary draft only. A qualified Pakistani lawyer should review this document before signing or use.",
                new_x="LMARGIN", new_y="NEXT"
            )
            download_label = "Download English PDF"

        pdf_data = bytes(pdf.output())
        st.success("PDF کامیابی سے تیار ہوگئی!" if urdu else "PDF generated successfully!")
        st.download_button(
            label=download_label, data=pdf_data,
            file_name=filename, mime="application/pdf"
        )
    except Exception as error:
        st.error(f"PDF Error: {error}")

# =====================================================
# LEGAL INFORMATION
# =====================================================
LEGAL_SOURCE_NOTE = (
    "General information only. Laws may be amended. Check the current text "
    "on the official Pakistan Code website (pakistancode.gov.pk) or consult a lawyer."
)

LEGAL_TOPICS = [
    ("Constitution of Pakistan (1973)", "constitution fundamental rights articles parliament judiciary",
     "**What it is:** Pakistan's supreme law, adopted in 1973.\n\n"
     "**Important areas:** Fundamental Rights (Articles 8–28), Principles of Policy (Articles 29–40), Parliament, Provinces and Judiciary.\n\n"
     "**Why it matters:** Laws must be consistent with the Constitution."),
    ("Fundamental Rights (Articles 8 to 28)", "fundamental rights article 9 10 10a 14 15 16 17 18 19 19a 20 23 25 25a",
     "**Some important Articles:**\n"
     "- Article 9: Security of person\n- Article 10: Safeguards on arrest and detention\n"
     "- Article 10A: Fair trial and due process\n- Article 14: Dignity of man\n"
     "- Article 19: Freedom of speech, subject to law\n- Article 19A: Right to information\n"
     "- Article 25: Equality of citizens\n- Article 25A: Right to education\n\n"
     "Read the complete current text before relying on any provision."),
    ("Pakistan Penal Code, 1860 (PPC)", "ppc penal code crime offence theft cheating 302 379 420 489-f 506",
     "**What it is:** The main criminal law defining offences and punishments.\n\n"
     "**Commonly referenced sections:** Section 302 (qatl-i-amd), 379 (theft), 420 (cheating), 489-F (dishonestly issuing a cheque), 506 (criminal intimidation).\n\n"
     "The wording and punishments must be checked against the current law."),
    ("Code of Criminal Procedure, 1898 (CrPC)", "crpc criminal procedure fir 154 bail 497 498 arrest",
     "**What it is:** Explains criminal case procedure, including reporting, investigation, arrest, bail and trial.\n\n"
     "**Common provisions:** Section 154 (FIR in cognizable cases), Section 497 (bail in certain cases), Section 498 (powers relating to bail).\n\n"
     "Bail depends on case facts and the court's decision."),
    ("Code of Civil Procedure, 1908 (CPC)", "cpc civil suit plaint written statement decree injunction appeal section 9 section 80",
     "**What it is:** Sets out civil court procedure.\n\n"
     "**Typical stages:** Plaint, written statement, issues, evidence, arguments, judgment, decree and appeal/execution.\n\n"
     "**Common provisions:** Section 9 (civil jurisdiction), Section 80 (notice before certain suits against Government), Order VII (plaint), Order VIII (written statement), Order XXXIX (temporary injunctions)."),
    ("Family Laws", "family law marriage nikah divorce talaq khula custody maintenance family court",
     "**Main laws include:** Muslim Family Laws Ordinance, 1961; Family Courts Act, 1964; Dissolution of Muslim Marriages Act, 1939; Guardians and Wards Act, 1890.\n\n"
     "Rules and procedures can vary by province and the circumstances of the case."),
    ("Basic Legal Procedures", "procedure fir legal notice complaint civil suit family court affidavit oath commissioner",
     "**FIR:** Report information about a cognizable offence to the relevant police station and request a copy.\n\n"
     "**Legal notice:** Clearly state facts, demand and response period. Keep proof of sending and delivery.\n\n"
     "**Civil suit:** Prepare the plaint and file it in the court with jurisdiction.\n\n"
     "**Affidavit:** State facts truthfully and arrange attestation as required.\n\n"
     "Fees, forms and procedures can differ by province and court.")
]

def page_legal_info():
    section_title("📚 Pakistani Law Information")
    st.caption(LEGAL_SOURCE_NOTE)
    query = st.text_input(
        "Search legal topics",
        placeholder="Example: bail, FIR, khula, Article 10",
        key="legal_search"
    ).strip().lower()
    shown = 0
    for title, keywords, body in LEGAL_TOPICS:
        if query and query not in (title + " " + keywords + " " + body).lower():
            continue
        shown += 1
        with st.expander(title, expanded=bool(query)):
            st.markdown(body)
    if shown == 0:
        st.warning("No topic matched your search. Try another word or ask the AI Assistant.")
    st.info(LEGAL_SOURCE_NOTE)

# =====================================================
# FAQ
# =====================================================
FAQS = [
    ("What is a legal notice?", "A legal notice is a formal written message informing another person of a claim, demand or intention to take legal action, often giving time to respond."),
    ("What is an affidavit?", "An affidavit is a written statement of facts made on oath and attested as required by the authority where it will be used."),
    ("What is a rent agreement?", "A rent agreement records landlord and tenant details, property address, rent, security deposit, duration, payment date, maintenance duties and termination terms."),
    ("What is an FIR?", "FIR means First Information Report. Section 154 of the Code of Criminal Procedure deals with recording information about a cognizable offence."),
    ("What is bail?", "Bail is conditional release of an accused person while proceedings continue. The court decides based on the law and facts."),
    ("How do I write an application?", "Include the date, recipient, subject, respectful greeting, clear request and facts, closing, name and contact details."),
    ("What is Khula?", "Khula is a legal process through which a wife may seek dissolution of marriage through the family court. Consult a family lawyer about the applicable procedure."),
    ("Can I use a Lexora AI document directly in court?", "No. Lexora AI creates preliminary drafts only. Have the document reviewed by a qualified Pakistani lawyer before signing or use."),
    ("Does Lexora AI give legal advice?", "No. It provides general information and preliminary drafts, not professional legal advice."),
    ("Can I create Urdu documents?", "Yes. Select Urdu on the Documents page. The Urdu PDF font file must be present beside app.py."),
    ("Which languages can I use with the AI Assistant?", "You can ask questions in English, Urdu or Roman Urdu.")
]

def page_faq():
    section_title("❓ Frequently Asked Legal Questions")
    query = st.text_input(
        "Search FAQs", placeholder="Example: bail, affidavit, rent",
        key="faq_search"
    ).strip().lower()
    shown = 0
    for question, answer in FAQS:
        if query and query not in (question + " " + answer).lower():
            continue
        shown += 1
        with st.expander(question, expanded=bool(query)):
            st.write(answer)
    if shown == 0:
        st.warning("No FAQ matched your search. Try the AI Assistant.")

# =====================================================
# ABOUT
# =====================================================
def page_about():
    section_title("ℹ️ About Lexora AI")
    info_card(
        "Our Purpose",
        "Lexora AI is a Pakistan-focused legal document drafting application designed "
        "to help users prepare preliminary document drafts in English and Urdu and "
        "understand basic legal terms and information."
    )
    info_card(
        "What It Offers",
        "• Legal document drafts with PDF download<br>"
        "• AI assistant for English, Urdu and Roman Urdu<br>"
        "• Simple guides to Pakistani laws<br>"
        "• Frequently asked questions and search"
    )
    info_card(
        "Important",
        "AI-generated information is not a substitute for professional legal advice. "
        "Always consult a qualified Pakistani lawyer for important legal decisions."
    )

# =====================================================
# AI ASSISTANT - GROQ API
# =====================================================
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are Lexora AI, a helpful assistant for Pakistani legal documents and basic legal information.

LANGUAGE:
- Reply in the same language the user writes in: English, Urdu or Roman Urdu.
- Use simple words and explain legal terms clearly.

PAKISTANI LEGAL TERMS:
FIR, bail, challan, nikah nama, talaq, khula, haq mehr, iqrarnama, mukhtar nama,
vakalatnama, hiba nama, registry, intiqal, fard, stay order, plaint, written statement,
decree, appeal, revision, oath commissioner, stamp paper, legal notice and affidavit.

ANSWER FORMAT:
- Short answer
- Key points
- What you can do next
- Please verify

STRICT RULES:
1. Never invent laws, sections, articles, citations or judgments.
2. Mention a legal provision only when highly certain. Otherwise say it must be verified.
3. If you do not know, say so clearly.
4. You are not a lawyer and cannot give a final legal opinion or promise an outcome.
5. For serious matters such as arrest, criminal cases, property disputes, custody or large sums,
   advise consulting a qualified Pakistani lawyer.
6. Keep answers relevant to Pakistan unless the user asks otherwise.
"""

def get_lexora_answer(messages):
    response = None
    try:
        api_key = st.secrets["GROQ_API_KEY"]
        response = requests.post(
            GROQ_API_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": GROQ_MODEL,
                "messages": messages,
                "temperature": 0.3,
                "max_tokens": 1500
            },
            timeout=90
        )
        response.raise_for_status()
        answer = response.json()["choices"][0]["message"]["content"]
        if not answer or not answer.strip():
            return None, "AI response was empty. Please try again."
        return answer.strip(), None
    except KeyError:
        return None, "GROQ_API_KEY is missing from Streamlit Secrets."
    except requests.exceptions.Timeout:
        return None, "Request timed out. Please check your connection and try again."
    except requests.exceptions.HTTPError:
        try:
            error_message = response.json()["error"]["message"]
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
    lines.append("Disclaimer: AI-generated information is not a substitute for professional legal advice.")
    return "\n".join(lines)

def start_new_chat():
    current = st.session_state.get("lexora_chat", [])
    if current:
        title = current[0]["content"].strip().replace("\n", " ")[:40]
        st.session_state.setdefault("lexora_archive", []).append({
            "title": title or "Chat",
            "messages": list(current)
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

    html("""
    <div class="chat-header">
        <div class="chat-title">⚖️ Lexora AI Assistant</div>
        <div class="chat-sub">Your Intelligent Pakistani Legal Document Assistant</div>
    </div>
    """)

    if not st.session_state.lexora_chat:
        html("""
        <div class="chat-info">
            <div class="chat-info-title">👋 Welcome to Lexora AI!</div>
            <div class="chat-info-text">Ask questions about Pakistani legal documents, agreements, contracts and legal notices.</div>
            <div class="chat-info-text">You can communicate in Urdu, Roman Urdu or English.</div>
        </div>
        """)

    col1, col2 = st.columns(2)
    with col1:
        st.button("➕ New Chat", key="chat_new", on_click=start_new_chat)
    with col2:
        if st.button("🗑️ Clear Chat", key="chat_clear"):
            st.session_state.lexora_chat = []
            st.session_state.lexora_pending = None
            st.rerun()

    if st.session_state.lexora_chat:
        st.download_button(
            "⬇️ Download This Chat",
            data=chat_as_text(st.session_state.lexora_chat),
            file_name="LexoraAI_Chat.txt",
            mime="text/plain"
        )

    # Show earlier messages
    for message in st.session_state.lexora_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Process a submitted message once
    if st.session_state.lexora_pending:
        prompt = st.session_state.lexora_pending
        st.session_state.lexora_pending = None
        st.session_state.lexora_chat.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Lexora AI is thinking..."):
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

    prompt = st.chat_input("Apna sawal likhein... / Type your question...")
    if prompt:
        st.session_state.lexora_pending = prompt
        st.rerun()

# =====================================================
# MAIN ROUTER
# =====================================================
render_nav()
st.divider()

current_page = st.session_state.nav_page
if current_page == "🏠 Home":
    page_home()
elif current_page == "📄 Documents":
    page_documents()
elif current_page == "🤖 AI Assistant":
    page_chat()
elif current_page == "📚 Legal Info":
    page_legal_info()
elif current_page == "❓ FAQ":
    page_faq()
elif current_page == "ℹ️ About":
    page_about()

page_footer()
