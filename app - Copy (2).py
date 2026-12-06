import requests
import streamlit as st
from fpdf import FPDF
from pathlib import Path

# =====================================================
# PAGE SETTINGS (must be the first Streamlit call)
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
# THEME: emerald, ivory and brass gold
# =====================================================
STYLE = """
<style>

:root {
    --em: #0B6B4D;
    --em-d: #063D2E;
    --em-l: #E4F2EA;
    --gold: #C9A227;
    --gold-l: #F6E7B0;
    --gold-d: #8A6D0B;
    --ink: #10261D;
    --muted: #4B5F55;
    --line: #D9E3DC;
}

/* ---------- page ---------- */
.stApp {
    background: linear-gradient(180deg, #F8F6EF 0%, #EEF5F0 100%) !important;
    color: var(--ink) !important;
}
[data-testid="stHeader"] { background: transparent !important; }
footer { visibility: hidden; }

.block-container {
    max-width: 1150px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* ---------- normal text ---------- */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] strong,
.stApp label,
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: var(--ink) !important;
}
.stApp a { color: #1D4ED8 !important; }

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * { color: var(--muted) !important; }

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: var(--ink) !important;
    font-weight: 700 !important;
}

hr { border-color: var(--line) !important; }

/* ---------- top brand ---------- */
.stApp .brand {
    text-align: center;
    margin-bottom: 8px;
}
.stApp .brand span {
    color: var(--em-d) !important;
    font-size: 28px;
    font-weight: 800;
    border-bottom: 3px solid var(--gold);
    padding-bottom: 4px;
}

/* ---------- hero ---------- */
.stApp .hero {
    background: linear-gradient(135deg, #052E23 0%, #0B6B4D 100%);
    border: 2px solid var(--gold);
    border-radius: 22px;
    padding: 52px 24px;
    text-align: center;
    margin-bottom: 24px;
    box-shadow: 0 12px 30px rgba(6, 61, 46, 0.30);
}
.stApp .hero .hero-title {
    color: #F6D77A !important;
    font-size: 52px;
    font-weight: 800;
    line-height: 1.15;
    margin: 0 0 10px 0;
}
.stApp .hero .hero-sub {
    color: #FFFFFF !important;
    font-size: 21px;
    font-weight: 600;
    margin: 4px 0;
}
.stApp .hero .hero-text {
    color: #D5EBDD !important;
    font-size: 16px;
    margin: 6px 0 0 0;
}

/* ---------- section titles ---------- */
.stApp .section-title {
    color: var(--em-d) !important;
    font-size: 25px;
    font-weight: 800;
    margin: 38px 0 16px 0;
    padding-bottom: 6px;
    border-bottom: 3px solid var(--gold);
    display: inline-block;
}

/* ---------- stats ---------- */
.stat {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-bottom: 4px solid var(--gold);
    border-radius: 14px;
    padding: 16px 8px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(6, 61, 46, 0.08);
}
.stApp .stat .stat-num {
    color: var(--em) !important;
    font-size: 28px;
    font-weight: 800;
}
.stApp .stat .stat-label {
    color: var(--muted) !important;
    font-size: 14px;
}

/* ---------- cards ---------- */
.card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-top: 5px solid var(--gold);
    border-radius: 16px;
    padding: 22px 14px;
    text-align: center;
    min-height: 200px;
    margin-bottom: 16px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    box-shadow: 0 5px 15px rgba(6, 61, 46, 0.08);
}
.card .card-icon {
    width: 54px;
    height: 54px;
    border-radius: 50%;
    background: var(--em-l);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    margin-bottom: 10px;
}
.stApp .card .card-title {
    color: var(--em-d) !important;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 2px;
}
.stApp .card .card-ur {
    color: var(--gold-d) !important;
    font-size: 18px;
    font-weight: 700;
    margin: 2px 0;
}
.stApp .card .card-text {
    color: var(--muted) !important;
    font-size: 15px;
    line-height: 1.55;
    margin-top: 4px;
}

.info-card {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border-left: 6px solid var(--gold);
    box-shadow: 0 4px 12px rgba(6, 61, 46, 0.08);
    margin-top: 20px;
}
.stApp .info-card .info-title {
    color: var(--em-d) !important;
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 6px;
}
.stApp .info-card .info-text {
    color: #2B3F35 !important;
    font-size: 16px;
    line-height: 1.7;
}

/* ---------- footer ---------- */
.stApp .footer {
    background: linear-gradient(135deg, #052E23 0%, #0B6B4D 100%);
    border: 2px solid var(--gold);
    padding: 24px;
    border-radius: 16px;
    text-align: center;
    margin-top: 35px;
}
.stApp .footer .footer-title {
    color: #F6D77A !important;
    font-size: 22px;
    font-weight: 800;
}
.stApp .footer .footer-text {
    color: #FFFFFF !important;
    font-size: 15px;
    margin-top: 3px;
}

/* ---------- inputs ---------- */
[data-testid="stTextInput"] div[data-baseweb="input"],
[data-testid="stTextInput"] div[data-baseweb="base-input"],
[data-testid="stNumberInput"] div[data-baseweb="input"],
[data-testid="stNumberInput"] div[data-baseweb="base-input"],
[data-testid="stDateInput"] div[data-baseweb="input"],
[data-testid="stDateInput"] div[data-baseweb="base-input"],
[data-testid="stTextArea"] div[data-baseweb="textarea"],
[data-testid="stTextArea"] div[data-baseweb="base-input"],
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 2px solid #B7CCBF !important;
    border-radius: 10px !important;
}

[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stDateInput"] div[data-baseweb="input"]:focus-within,
[data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
    border-color: var(--em) !important;
}

.stApp input,
.stApp textarea {
    background-color: #FFFFFF !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    caret-color: var(--ink) !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}
.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #6B7F75 !important;
    -webkit-text-fill-color: #6B7F75 !important;
    opacity: 1 !important;
}

[data-testid="stDateInput"] *,
[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

[data-testid="stSelectbox"] svg,
[data-testid="stDateInput"] svg {
    fill: var(--ink) !important;
    color: var(--ink) !important;
}

[data-testid="stNumberInput"] button {
    background-color: var(--em-l) !important;
    color: var(--ink) !important;
}
[data-testid="stNumberInput"] button svg {
    fill: var(--ink) !important;
    color: var(--ink) !important;
}

div[data-baseweb="menu"],
div[data-baseweb="popover"] ul,
ul[role="listbox"] { background-color: #FFFFFF !important; }

ul[role="listbox"] *,
div[data-baseweb="menu"] *,
li[role="option"],
li[role="option"] * {
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background-color: var(--em-l) !important;
}

/* ---------- buttons ---------- */
.stButton button,
[data-testid="stButton"] button {
    width: 100% !important;
    min-height: 46px !important;
    border-radius: 12px !important;
    background: #FFFFFF !important;
    border: 2px solid var(--gold) !important;
    box-shadow: 0 2px 6px rgba(6, 61, 46, 0.10);
}
.stButton button p,
.stButton button span,
[data-testid="stButton"] button p,
[data-testid="stButton"] button span {
    color: var(--em-d) !important;
    font-weight: 700 !important;
}
.stButton button:hover,
[data-testid="stButton"] button:hover {
    background: var(--gold-l) !important;
}

.stButton button[kind="primary"],
[data-testid="stButton"] button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"],
[data-testid="stButton"] button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #0B6B4D, #063D2E) !important;
    border: 2px solid #063D2E !important;
}
.stButton button[kind="primary"] p,
.stButton button[kind="primary"] span,
[data-testid="stButton"] button[kind="primary"] p,
[data-testid="stButton"] button[kind="primary"] span,
.stButton button[data-testid="stBaseButton-primary"] p,
[data-testid="stButton"] button[data-testid="stBaseButton-primary"] p {
    color: #FFFFFF !important;
}
.stButton button[kind="primary"]:hover,
[data-testid="stButton"] button[kind="primary"]:hover {
    background: linear-gradient(135deg, #0E7C5A, #0B6B4D) !important;
}

.stDownloadButton button,
[data-testid="stDownloadButton"] button {
    width: 100% !important;
    min-height: 46px !important;
    border-radius: 12px !important;
    background: linear-gradient(135deg, #C9A227, #B38E12) !important;
    border: none !important;
}
.stDownloadButton button p,
.stDownloadButton button span,
[data-testid="stDownloadButton"] button p,
[data-testid="stDownloadButton"] button span {
    color: #10261D !important;
    font-weight: 800 !important;
}

/* ---------- alerts ---------- */
[data-testid="stAlert"] {
    background-color: #FFFBEA !important;
    border: 1px solid var(--gold) !important;
    border-radius: 12px !important;
}
[data-testid="stAlert"],
[data-testid="stAlert"] *,
[data-testid="stAlert"] p {
    color: var(--ink) !important;
    font-size: 15px !important;
}

/* ---------- expanders ---------- */
[data-testid="stExpander"] details {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-left: 5px solid var(--gold) !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: var(--em-d) !important;
    font-weight: 700 !important;
}
[data-testid="stExpander"] summary svg { fill: var(--em-d) !important; }
[data-testid="stExpander"] p,
[data-testid="stExpander"] li {
    color: #1E3329 !important;
    line-height: 1.7;
}
[data-testid="stExpander"] strong { color: var(--em-d) !important; }

/* ---------- chatbot ---------- */
.stApp .chat-header {
    background: linear-gradient(135deg, #052E23 0%, #0B6B4D 100%);
    border: 2px solid var(--gold);
    padding: 26px 15px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 20px;
}
.stApp .chat-header .chat-title {
    color: #F6D77A !important;
    font-size: clamp(24px, 5vw, 34px);
    font-weight: 800;
}
.stApp .chat-header .chat-sub {
    color: #FFFFFF !important;
    font-size: 15px;
    margin-top: 8px;
}

.chat-info {
    background: #FFFFFF;
    padding: 16px;
    border-radius: 12px;
    border-left: 6px solid var(--gold);
    box-shadow: 0 4px 12px rgba(6, 61, 46, 0.08);
    margin-bottom: 15px;
}
.stApp .chat-info .chat-info-title {
    color: var(--em-d) !important;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 6px;
}
.stApp .chat-info .chat-info-text {
    color: #2B3F35 !important;
    font-size: 16px;
    line-height: 1.7;
    margin-bottom: 4px;
}

[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-left: 5px solid var(--gold) !important;
    border-radius: 14px !important;
    padding: 12px !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: var(--ink) !important;
    font-size: 16px;
    line-height: 1.7;
}
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 { color: var(--em-d) !important; }

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
    unicode-bidi: plaintext;
}

pre,
[data-testid="stCode"],
[data-testid="stCode"] pre {
    background-color: #EEF5F0 !important;
    border: 1px solid var(--line) !important;
    border-radius: 10px !important;
}
pre code, pre code span,
[data-testid="stCode"] code, [data-testid="stCode"] span {
    background-color: transparent !important;
    color: #063D2E !important;
}
code {
    background-color: #EEF5F0 !important;
    color: #063D2E !important;
    border-radius: 6px;
    padding: 2px 6px;
}

[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {
    background-color: #EEF5F0 !important;
}

[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] div[data-baseweb="textarea"],
[data-testid="stChatInput"] div[data-baseweb="base-input"] {
    background-color: #FFFFFF !important;
}
[data-testid="stChatInput"] {
    border: 2px solid var(--gold) !important;
    border-radius: 14px !important;
}
[data-testid="stChatInput"] textarea {
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    font-size: 16px !important;
}
[data-testid="stChatInputSubmitButton"],
[data-testid="stChatInput"] button {
    background-color: var(--em) !important;
    border-radius: 10px !important;
}
[data-testid="stChatInputSubmitButton"] svg,
[data-testid="stChatInput"] button svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

[data-testid="stSpinner"],
[data-testid="stSpinner"] * { color: var(--ink) !important; }

/* ---------- one gentle entrance, hero only ---------- */
@keyframes heroIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
.hero { animation: heroIn 0.6s ease both; }

@media (prefers-reduced-motion: reduce) {
    .hero { animation: none; }
}

/* ---------- mobile ---------- */
@media screen and (max-width: 768px) {
    .stApp .hero .hero-title { font-size: 34px; }
    .stApp .hero { padding: 30px 14px; }
    .stApp .chat-header { padding: 18px 10px; }
    .stApp input, .stApp textarea { font-size: 16px !important; }
    [data-testid="stMarkdownContainer"] p { overflow-wrap: anywhere !important; }
}

</style>
"""

st.markdown(STYLE, unsafe_allow_html=True)


# =====================================================
# SMALL HELPERS
# =====================================================
def html(block):
    """Render an HTML block on one line so Markdown never treats it as code."""
    one_line = " ".join(line.strip() for line in block.strip().splitlines())
    st.markdown(one_line, unsafe_allow_html=True)


def section_title(text):
    html(f'<div class="section-title">{text}</div>')


def card(icon, title, text, urdu=""):
    urdu_line = f'<div class="card-ur">{urdu}</div>' if urdu else ""
    html(
        f'<div class="card">'
        f'<div class="card-icon">{icon}</div>'
        f'<div class="card-title">{title}</div>'
        f'{urdu_line}'
        f'<div class="card-text">{text}</div>'
        f'</div>'
    )


def info_card(title, text):
    html(
        f'<div class="info-card">'
        f'<div class="info-title">{title}</div>'
        f'<div class="info-text">{text}</div>'
        f'</div>'
    )


def go_to(page_name):
    st.session_state.nav_page = page_name


def latin(text):
    """Make text safe for the built-in English PDF font."""
    swaps = {
        "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-",
        "\u2026": "...",
    }
    text = str(text)
    for old, new in swaps.items():
        text = text.replace(old, new)
    return text.encode("latin-1", "replace").decode("latin-1")


def render_nav():
    cols = st.columns(len(PAGES))
    for index, (col, page) in enumerate(zip(cols, PAGES)):
        with col:
            st.button(
                page,
                key=f"nav_{index}",
                type="primary" if page == st.session_state.nav_page else "secondary",
                on_click=go_to,
                args=(page,)
            )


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

    stats = [
        ("3", "Document types"),
        ("2", "Languages"),
        ("24/7", "AI assistant"),
        ("PDF", "Instant download"),
    ]

    for col, (number, label) in zip(st.columns(4), stats):
        with col:
            html(
                f'<div class="stat"><div class="stat-num">{number}</div>'
                f'<div class="stat-label">{label}</div></div>'
            )

    section_title("Our Legal Documents | ہماری قانونی دستاویزات")

    c1, c2, c3 = st.columns(3)

    with c1:
        card("🏠", "Rent Agreement", "Prepare rental agreement drafts.", "کرایہ نامہ")
    with c2:
        card("📄", "Affidavit", "Prepare affidavit drafts.", "حلف نامہ")
    with c3:
        card("⚖️", "Legal Notice", "Prepare legal notice drafts.", "قانونی نوٹس")

    section_title("Start Here | یہاں سے شروع کریں")

    b1, b2, b3 = st.columns(3)

    with b1:
        st.button("📄 Create a Document", key="home_docs",
                  on_click=go_to, args=("📄 Documents",))
    with b2:
        st.button("🤖 Ask the AI Assistant", key="home_chat",
                  on_click=go_to, args=("🤖 AI Assistant",))
    with b3:
        st.button("📚 Read Legal Information", key="home_info",
                  on_click=go_to, args=("📚 Legal Info",))

    section_title("How It Works")

    s1, s2, s3 = st.columns(3)

    with s1:
        card("1️⃣", "Choose", "Select the document you need, in English or Urdu.")
    with s2:
        card("2️⃣", "Fill in", "Enter the details. Required fields are checked for you.")
    with s3:
        card("3️⃣", "Download", "Get a PDF draft, then have a lawyer review it.")

    section_title("What You Can Do on Lexora AI")

    f1, f2, f3 = st.columns(3)

    with f1:
        card("🤖", "AI Assistant",
             "Ask questions in Urdu, Roman Urdu or English and get clear, structured answers.")
    with f2:
        card("📚", "Legal Information",
             "Simple guides to the Constitution, PPC, CrPC, CPC, family laws and basic procedures.")
    with f3:
        card("❓", "FAQs",
             "Quick answers to common legal questions, with a search box.")

    st.info(
        "First time here? Start with the Documents page, "
        "or ask the AI Assistant a question. "
        "Everything here is a preliminary draft or general information, "
        "not legal advice."
    )


# =====================================================
# DOCUMENTS
# =====================================================
def page_documents():

    section_title("Create Your Legal Document")

    language = st.selectbox(
        "Select Language / زبان منتخب کریں",
        ["English", "اردو"]
    )

    urdu = language == "اردو"

    if urdu:
        document = st.selectbox(
            "دستاویز منتخب کریں",
            ["کرایہ نامہ", "حلف نامہ", "قانونی نوٹس"]
        )
        is_rent = document == "کرایہ نامہ"
        is_affidavit = document == "حلف نامہ"
    else:
        document = st.selectbox(
            "Select Document",
            ["Rent Agreement", "Affidavit", "Legal Notice"]
        )
        is_rent = document == "Rent Agreement"
        is_affidavit = document == "Affidavit"

    st.divider()

    details = []
    required_ok = False
    button_label = "Generate"

    # ---------- RENT AGREEMENT ----------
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

        rent_text = f"{rent} روپے" if urdu else f"{rent} PKR"
        deposit_text = f"{deposit} روپے" if urdu else f"{deposit} PKR"

        details = [
            ("Landlord", "مالک مکان", landlord),
            ("Tenant", "کرایہ دار", tenant),
            ("Property Address", "جائیداد کا پتہ", address),
            ("Monthly Rent", "ماہانہ کرایہ", rent_text),
            ("Security Deposit", "ضمانتی رقم", deposit_text),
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

        required_ok = bool(
            landlord.strip()
            and tenant.strip()
            and address.strip()
            and duration.strip()
            and rent > 0
        )

    # ---------- AFFIDAVIT ----------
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

        required_ok = bool(
            applicant.strip()
            and father.strip()
            and cnic.strip()
            and affidavit_address.strip()
            and statement.strip()
        )

    # ---------- LEGAL NOTICE ----------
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

        days_text = f"{reply_days} دن" if urdu else f"{reply_days} days"

        details = [
            ("Sender Name", "نوٹس بھیجنے والے کا نام", sender),
            ("Sender Address", "نوٹس بھیجنے والے کا پتہ", sender_address),
            ("Receiver Name", "نوٹس وصول کرنے والے کا نام", receiver),
            ("Receiver Address", "نوٹس وصول کرنے والے کا پتہ", receiver_address),
            ("Subject", "موضوع", subject),
            ("Notice Details", "نوٹس کی تفصیلات", notice_details),
            ("Reply Period", "جواب دینے کی مدت", days_text),
            ("Notice Date", "نوٹس کی تاریخ", str(notice_date)),
            ("Signature", "دستخط", sender_sign or "________________"),
        ]

        required_ok = bool(
            sender.strip()
            and sender_address.strip()
            and receiver.strip()
            and receiver_address.strip()
            and subject.strip()
            and notice_details.strip()
        )

    # ---------- PDF GENERATION ----------
    st.divider()

    if not st.button(button_label, key="generate_pdf", type="primary"):
        return

    if not required_ok:
        st.error(
            "تمام ضروری معلومات درج کریں۔"
            if urdu else
            "Please fill in all required fields."
        )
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

            pdf.set_text_shaping(
                use_shaping_engine=True,
                direction="rtl",
                script="arab",
                language="urd"
            )

            if is_rent:
                title = "کرایہ نامہ"
                filename = "LexoraAI_Urdu_Rent_Agreement.pdf"
            elif is_affidavit:
                title = "حلف نامہ"
                filename = "LexoraAI_Urdu_Affidavit.pdf"
            else:
                title = "قانونی نوٹس"
                filename = "LexoraAI_Urdu_Legal_Notice.pdf"

            pdf.set_font("Noto", size=18)
            pdf.multi_cell(
                180, 20, title,
                align="R", wrapmode="CHAR",
                new_x="LMARGIN", new_y="NEXT"
            )

            pdf.set_draw_color(11, 107, 77)
            pdf.line(15, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(5)

            pdf.set_font("Noto", size=13)

            for english_label, urdu_label, value in details:
                pdf.multi_cell(
                    180, 20, f"{urdu_label}: {value}",
                    align="R", wrapmode="CHAR",
                    new_x="LMARGIN", new_y="NEXT"
                )
                pdf.ln(2)

            pdf.ln(5)
            pdf.multi_cell(
                180, 20,
                "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ "
                "دستخط یا استعمال سے پہلے پاکستانی وکیل سے "
                "اس کا جائزہ ضرور کروائیں۔",
                align="R", wrapmode="CHAR",
                new_x="LMARGIN", new_y="NEXT"
            )

            download_label = "اردو PDF ڈاؤن لوڈ کریں"

        else:

            if is_rent:
                title = "RENT AGREEMENT"
                filename = "LexoraAI_English_Rent_Agreement.pdf"
            elif is_affidavit:
                title = "AFFIDAVIT"
                filename = "LexoraAI_English_Affidavit.pdf"
            else:
                title = "LEGAL NOTICE"
                filename = "LexoraAI_English_Legal_Notice.pdf"

            pdf.set_font("Helvetica", "B", 18)
            pdf.multi_cell(
                180, 12, title,
                align="C",
                new_x="LMARGIN", new_y="NEXT"
            )

            pdf.set_draw_color(11, 107, 77)
            pdf.line(15, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(5)

            for english_label, urdu_label, value in details:

                pdf.set_font("Helvetica", "B", 11)
                pdf.multi_cell(
                    180, 7, latin(english_label) + ":",
                    new_x="LMARGIN", new_y="NEXT"
                )

                pdf.set_font("Helvetica", size=11)
                pdf.multi_cell(
                    180, 7, latin(value),
                    new_x="LMARGIN", new_y="NEXT"
                )

                pdf.ln(2)

            pdf.ln(5)
            pdf.set_font("Helvetica", size=10)
            pdf.multi_cell(
                180, 7,
                "Important: This is a preliminary draft only. "
                "A qualified Pakistani lawyer should review "
                "this document before signing or use.",
                new_x="LMARGIN", new_y="NEXT"
            )

            download_label = "Download English PDF"

        pdf_data = bytes(pdf.output())

        st.success(
            "PDF کامیابی سے تیار ہوگئی!" if urdu
            else "PDF generated successfully!"
        )

        st.download_button(
            label=download_label,
            data=pdf_data,
            file_name=filename,
            mime="application/pdf"
        )

    except Exception as error:
        st.error(f"PDF Error: {error}")


# =====================================================
# FOOTER
# =====================================================
def page_footer():

    st.warning(
        "Legal Disclaimer: Lexora AI creates preliminary document drafts only. "
        "It does not provide legal advice. Have every document reviewed "
        "by a qualified Pakistani lawyer before signing or use."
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
# LEGAL INFORMATION (general guidance only)
# =====================================================
LEGAL_SOURCE_NOTE = (
    "General information only. Laws are amended from time to time. "
    "Check the current text on the official Pakistan Code website "
    "(pakistancode.gov.pk) or ask a qualified Pakistani lawyer."
)

LEGAL_TOPICS = [
    {
        "title": "Constitution of Pakistan (1973)",
        "keywords": "constitution fundamental rights principles of policy parliament judiciary",
        "body": """
**What it is:** The supreme law of Pakistan, adopted in 1973. Other laws must be consistent with it.

**Parts worth knowing:**
- Fundamental Rights: Articles 8 to 28
- Principles of Policy: Articles 29 to 40
- Parliament, the Provinces and the Judiciary

**Why it matters:** If an ordinary law conflicts with a Fundamental Right, Article 8 says that law is void to the extent of the conflict.
""",
    },
    {
        "title": "Fundamental Rights (Articles 8 to 28)",
        "keywords": "fundamental rights article 9 10 10a 14 15 16 17 18 19 20 23 25 25a arrest fair trial equality speech education",
        "body": """
**Some well-known Articles:**
- Article 8: laws inconsistent with Fundamental Rights are void
- Article 9: security of person
- Article 10: safeguards on arrest and detention (includes being told the grounds of arrest, access to a lawyer, and being produced before a magistrate within 24 hours, excluding travel time)
- Article 10A: right to a fair trial and due process
- Article 14: dignity of man
- Article 15: freedom of movement
- Article 16: freedom of assembly
- Article 17: freedom of association
- Article 18: freedom of trade, business or profession
- Article 19: freedom of speech (subject to reasonable restrictions)
- Article 19A: right to information
- Article 20: freedom of religion
- Article 23: right to property
- Article 25: equality of citizens
- Article 25A: right to education

**Note:** Some rights carry conditions or restrictions. Read the full Article before relying on it.
""",
    },
    {
        "title": "Pakistan Penal Code, 1860 (PPC)",
        "keywords": "ppc penal code offence crime punishment theft cheating cheque 302 379 420 489-f 506",
        "body": """
**What it is:** The main criminal law that defines offences and their punishments.

**A few commonly mentioned sections:**
- Section 302: punishment for intentional murder (qatl-i-amd)
- Section 379: punishment for theft
- Section 420: cheating and dishonestly inducing delivery of property
- Section 489-F: dishonestly issuing a cheque
- Section 506: criminal intimidation

**Note:** Punishments and wording have been amended over time. Always check the current text of a section.
""",
    },
    {
        "title": "Code of Criminal Procedure, 1898 (CrPC)",
        "keywords": "crpc criminal procedure fir 154 bail 497 498 arrest police investigation trial",
        "body": """
**What it is:** The law that explains the procedure for criminal cases: reporting, investigation, arrest, bail and trial.

**Commonly mentioned sections:**
- Section 154: recording of a First Information Report (FIR) in cognizable cases
- Section 497: bail in non-bailable offences
- Section 498: bail before arrest and other directions about bail

**Note:** Whether bail is granted depends on the facts of the case and is decided by the court.
""",
    },
    {
        "title": "Code of Civil Procedure, 1908 (CPC)",
        "keywords": "cpc civil procedure suit plaint written statement decree injunction stay order appeal section 9 section 80",
        "body": """
**What it is:** The law that explains the procedure of civil courts, from filing a suit to execution of a decree.

**Typical stages of a civil suit:**
- Plaint (the suit filed by the plaintiff)
- Written statement (the reply of the defendant)
- Framing of issues, evidence and arguments
- Judgment and decree
- Appeal or execution

**Commonly mentioned provisions:**
- Section 9: civil courts can try all civil suits unless barred
- Section 80: notice before suing the Government or a public officer (check the current requirements)
- Order VII: plaint
- Order VIII: written statement
- Order XXXIX: temporary injunctions (often called stay orders)
""",
    },
    {
        "title": "Family Laws",
        "keywords": "family law marriage nikah divorce talaq khula custody guardian maintenance family court mflo",
        "body": """
**Main laws:**
- Muslim Family Laws Ordinance, 1961: marriage registration, divorce procedure and related matters
- Family Courts Act, 1964: family courts handle marriage, dissolution, dower, maintenance and custody disputes
- Dissolution of Muslim Marriages Act, 1939: grounds on which a wife can seek dissolution of marriage
- Guardians and Wards Act, 1890: guardianship and custody of minors

**Good to know:** Family courts usually try to reconcile the parties before the trial. Rules and procedures may differ by province and by religion of the parties.
""",
    },
    {
        "title": "Basic Legal Procedures",
        "keywords": "procedure fir legal notice complaint civil suit family court affidavit oath commissioner steps how to",
        "body": """
**Filing an FIR (general steps):**
- Go to the police station that covers the area of the incident
- Give the information (orally or in writing); it is recorded in the FIR register
- Ask for your copy of the FIR
- If the police do not register it, you can approach a senior police officer or apply to the Justice of the Peace (verify the current process)

**Sending a legal notice:**
- State the facts, your demand and the time given to reply
- Send it by registered post or courier and keep the receipts

**Filing a civil suit:**
- Prepare the plaint with the facts and the relief you want
- File it in the court that has jurisdiction, with the required court fee
- Serve notice to the other side through the court

**Making an affidavit:**
- Write facts clearly and truthfully
- It is normally attested by an Oath Commissioner or Notary Public (check the requirement for your purpose)

**Remember:** Steps, fees and stamp paper rules can differ by province and by court. A lawyer can confirm the exact steps for your case.
""",
    },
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

    for topic in LEGAL_TOPICS:

        searchable = (
            topic["title"] + " " + topic["keywords"] + " " + topic["body"]
        ).lower()

        if query and query not in searchable:
            continue

        shown += 1

        with st.expander(topic["title"], expanded=bool(query)):
            st.markdown(topic["body"])

    if shown == 0:
        st.warning(
            "No topic matched your search. Try another word, "
            "or ask the AI Assistant."
        )

    st.info(LEGAL_SOURCE_NOTE)


# =====================================================
# FAQ
# =====================================================
FAQS = [
    (
        "What is a legal notice?",
        "A legal notice is a formal written message that informs another person "
        "of a claim, demand or intention to take legal action, usually giving "
        "a period of time to respond. It is normally sent by registered post or "
        "courier so that there is proof of delivery."
    ),
    (
        "What is an affidavit?",
        "An affidavit is a written statement of facts made on oath. It is "
        "normally attested by an Oath Commissioner or Notary Public. The exact "
        "requirement depends on where it will be used."
    ),
    (
        "What is a rent agreement and what should it include?",
        "A rent agreement records the terms between landlord and tenant. "
        "It usually includes both names, the property address, monthly rent, "
        "security deposit, duration, payment date, maintenance duties, "
        "termination conditions and witness details. Stamp paper rules differ "
        "by province, so check them locally."
    ),
    (
        "What is an FIR?",
        "FIR stands for First Information Report. It is the first written "
        "record made by the police about a cognizable offence, under section 154 "
        "of the Code of Criminal Procedure. You are entitled to a copy."
    ),
    (
        "What is bail?",
        "Bail is the temporary release of an accused person while the case is "
        "pending, usually on conditions such as a surety. Whether bail is granted "
        "is decided by the court based on the facts of the case."
    ),
    (
        "How do I write an application?",
        "A simple application has: the date, the address of the person or office "
        "you are writing to, a clear subject line, a respectful greeting, a short "
        "body that explains the problem and your request, a closing line and your "
        "name, address and contact details."
    ),
    (
        "What is Khula?",
        "Khula is a way for a wife to seek dissolution of marriage through the "
        "family court. The Family Courts Act, 1964 and the Dissolution of Muslim "
        "Marriages Act, 1939 are among the laws connected with such cases. "
        "Please consult a family lawyer for your situation."
    ),
    (
        "Can I use a document from Lexora AI directly in court?",
        "No. Lexora AI creates preliminary drafts only. Have every document "
        "reviewed by a qualified Pakistani lawyer before you sign or use it."
    ),
    (
        "Does Lexora AI give legal advice?",
        "No. It gives general information and drafts. It is not a lawyer and "
        "cannot replace professional legal advice."
    ),
    (
        "Can I get my document in Urdu?",
        "Yes. Choose Urdu on the Documents page and the PDF will be created in Urdu."
    ),
    (
        "Which languages can I use with the AI Assistant?",
        "You can write in English, Urdu or Roman Urdu."
    ),
]


def page_faq():

    section_title("❓ Frequently Asked Legal Questions")

    query = st.text_input(
        "Search FAQs",
        placeholder="Example: bail, affidavit, rent",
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
        st.warning(
            "No FAQ matched your search. "
            "Try the AI Assistant for a detailed answer."
        )


# =====================================================
# ABOUT
# =====================================================
def page_about():

    section_title("ℹ️ About Lexora AI")

    info_card(
        "Our Purpose",
        "Lexora AI is a Pakistan-focused legal document drafting application "
        "designed to help users prepare preliminary document drafts in English "
        "and Urdu, understand basic legal terms, and find general legal "
        "information in one place."
    )

    info_card(
        "What It Offers",
        "• Legal document drafts with PDF download<br>"
        "• An AI assistant that understands English, Urdu and Roman Urdu<br>"
        "• Simple guides to Pakistani laws<br>"
        "• FAQs and search"
    )

    info_card(
        "Important",
        "AI-generated information is not a substitute for professional legal "
        "advice. Always consult a qualified Pakistani lawyer for important "
        "legal decisions."
    )


# =====================================================
# AI ASSISTANT (Groq API)
# =====================================================
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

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

        result = response.json()
        answer = result["choices"][0]["message"]["content"]

        if not answer or not answer.strip():
            return None, "AI response empty hai. Dobara try karein."

        return answer.strip(), None

    except KeyError:
        return None, "GROQ_API_KEY Secrets mein available nahi hai."

    except requests.exceptions.Timeout:
        return None, "Request timeout. Internet check karke dobara try karein."

    except requests.exceptions.HTTPError:

        try:
            error_message = response.json()["error"]["message"]
        except Exception:
            error_message = response.text[:500]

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
        "Disclaimer: AI-generated information is not a substitute "
        "for professional legal advice."
    )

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

    archive = st.session_state.get("lexora_archive", [])

    if archive:

        with st.expander(f"🕘 Previous chats ({len(archive)})"):

            for index, item in enumerate(archive):
                st.button(
                    item["title"],
                    key=f"chat_old_{index}",
                    on_click=load_old_chat,
                    args=(index,)
                )

    if not st.session_state.lexora_chat:

        st.markdown("**Try asking:**")

        suggestions = [
            "What is a legal notice?",
            "Rent agreement kya hota hai?",
            "How to write an application?",
        ]

        cols = st.columns(3)

        for index, suggestion in enumerate(suggestions):

            with cols[index]:

                if st.button(suggestion, key=f"lexora_suggestion_{index}"):
                    st.session_state.lexora_pending = suggestion
                    st.rerun()

    for message in st.session_state.lexora_chat:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Type your legal question here...")

    if question and question.strip():
        st.session_state.lexora_pending = question.strip()
        st.rerun()

    if st.session_state.lexora_pending:

        current_question = st.session_state.lexora_pending
        st.session_state.lexora_pending = None

        with st.chat_message("user"):
            st.markdown(current_question)

        history = st.session_state.lexora_chat[-10:]

        messages = (
            [{"role": "system", "content": SYSTEM_PROMPT}]
            + history
            + [{"role": "user", "content": current_question}]
        )

        with st.chat_message("assistant"):

            with st.spinner("Lexora is thinking..."):
                answer, error = get_lexora_answer(messages)

            if error:
                st.error(error)

            else:
                st.markdown(answer)

                st.session_state.lexora_chat.append(
                    {"role": "user", "content": current_question}
                )
                st.session_state.lexora_chat.append(
                    {"role": "assistant", "content": answer}
                )


# =====================================================
# NAVIGATION AND PAGE ROUTING
# =====================================================
html('<div class="brand"><span>⚖️ Lexora AI</span></div>')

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

else:
    page_about()

page_footer()
