import streamlit as st
from fpdf import FPDF
from pathlib import Path

# PAGE SETTINGS
st.set_page_config(
    page_title="Lexora AI | Pakistan Legal Documents",
    page_icon="⚖️",
    layout="wide"
)

# DARK PROFESSIONAL DESIGN
st.markdown("""
<style>
.stApp {
    background: #0b1424 !important;
    color: #f1f5f9 !important;
}

[data-testid="stHeader"] {
    background: #0b1424 !important;
}

.main .block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #e2e8f0;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #f4c76b !important;
}

.hero {
    background: linear-gradient(120deg, #142b49, #1d4268);
    padding: 40px 20px;
    border: 1px solid #c69c45;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}

.hero h1 {
    color: #f4c76b !important;
    font-size: 44px;
}

.hero p {
    color: #ffffff !important;
    font-size: 17px;
}

.section-title {
    color: #f4c76b !important;
    font-size: 25px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.doc-card {
    background: #172940;
    border: 1px solid #c69c45;
    border-radius: 15px;
    padding: 22px 12px;
    text-align: center;
    min-height: 160px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.doc-card h3 {
    color: #f4c76b !important;
    font-size: 19px;
}

.doc-card p {
    color: #e2e8f0 !important;
    font-size: 14px;
}

.info-card {
    background: #172940;
    padding: 22px;
    border-radius: 14px;
    border-left: 5px solid #c69c45;
    margin-top: 20px;
}

.info-card h3 {
    color: #f4c76b !important;
}

.info-card p {
    color: #e2e8f0 !important;
}

/* INPUT BOXES */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input {
    background-color: #172940 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #71849c !important;
    border-radius: 8px !important;
    caret-color: #f4c76b !important;
}

[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder {
    color: #bdc9d8 !important;
    -webkit-text-fill-color: #bdc9d8 !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #172940 !important;
    color: #ffffff !important;
    border-color: #71849c !important;
}

[data-testid="stSelectbox"] div,
[data-testid="stSelectbox"] input {
    color: #ffffff !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #172940 !important;
}

[role="option"] {
    background-color: #172940 !important;
    color: #ffffff !important;
}

/* DATE INPUT */
[data-testid="stDateInput"] input {
    background-color: #172940 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #71849c !important;
}

/* BUTTONS */
.stButton > button {
    background: #c69c45 !important;
    color: #102542 !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
}

.stButton > button:hover {
    background: #f4c76b !important;
    color: #102542 !important;
}

.stDownloadButton > button {
    background: #16845a !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    width: 100%;
}

.stDownloadButton > button:hover {
    background: #20a06d !important;
    color: white !important;
}

/* DIVIDER AND FOOTER */
hr {
    border-color: #40536b !important;
}

.footer {
    background: #142b49;
    border: 1px solid #c69c45;
    color: white;
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    margin-top: 35px;
}

.footer h3,
.footer p {
    color: white !important;
}

/* WARNING TEXT */
[data-testid="stAlert"] {
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)


# HERO SECTION
st.markdown("""
<div class="hero">
    <h1>⚖️ Lexora AI</h1>
    <p>Pakistan Legal Document Generator</p>
    <p>Create preliminary legal document drafts in English and Urdu.</p>
</div>
""", unsafe_allow_html=True)


# DOCUMENT CARDS
st.markdown("""
<div class="section-title">
Our Legal Documents | ہماری قانونی دستاویزات
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="doc-card">
        <h3>🏠 Rent Agreement</h3>
        <p>کرایہ نامہ</p>
        <p>Prepare rental agreement drafts.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="doc-card">
        <h3>📄 Affidavit</h3>
        <p>حلف نامہ</p>
        <p>Prepare affidavit drafts.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="doc-card">
        <h3>⚖️ Legal Notice</h3>
        <p>قانونی نوٹس</p>
        <p>Prepare legal notice drafts.</p>
    </div>
    """, unsafe_allow_html=True)


st.divider()

st.markdown("""
<div class="section-title">
Create Your Legal Document
</div>
""", unsafe_allow_html=True)


# LANGUAGE SELECTION
language = st.selectbox(
    "Select Language / زبان منتخب کریں",
    ["English", "اردو"]
)

urdu = language == "اردو"


# DOCUMENT SELECTION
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

is_notice = not is_rent and not is_affidavit

st.divider()

details = []
required_ok = False


# RENT AGREEMENT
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
        ("Monthly Rent", "ماہانہ کرایہ", f"{rent} PKR" if not urdu else f"{rent} روپے"),
        ("Security Deposit", "ضمانتی رقم", f"{deposit} PKR" if not urdu else f"{deposit} روپے"),
        ("Payment Date", "کرایہ ادا کرنے کی تاریخ", payment or "Not specified"),
        ("Duration", "معاہدے کی مدت", duration),
        ("Start Date", "تاریخ آغاز", str(start_date)),
        ("Maintenance", "مرمت اور دیکھ بھال", maintenance or "Not specified"),
        ("Termination Conditions", "معاہدہ ختم کرنے کی شرائط", termination or "Not specified"),
        ("Landlord Signature", "مالک مکان کے دستخط", landlord_sign or "________________"),
        ("Tenant Signature", "کرایہ دار کے دستخط", tenant_sign or "________________"),
        ("First Witness", "پہلا گواہ", witness1 or "________________"),
        ("Second Witness", "دوسرا گواہ", witness2 or "________________")
    ]

    required_ok = bool(
        landlord.strip()
        and tenant.strip()
        and address.strip()
        and duration.strip()
        and rent > 0
    )


# AFFIDAVIT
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
        ("Applicant Signature", "درخواست گزار کے دستخط", applicant_sign or "________________")
    ]

    required_ok = bool(
        applicant.strip()
        and father.strip()
        and cnic.strip()
        and affidavit_address.strip()
        and statement.strip()
    )


# LEGAL NOTICE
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
        ("Reply Period", "جواب دینے کی مدت", f"{reply_days} days" if not urdu else f"{reply_days} دن"),
        ("Notice Date", "نوٹس کی تاریخ", str(notice_date)),
        ("Signature", "دستخط", sender_sign or "________________")
    ]

    required_ok = bool(
        sender.strip()
        and sender_address.strip()
        and receiver.strip()
        and receiver_address.strip()
        and subject.strip()
        and notice_details.strip()
    )


# PDF GENERATION
st.divider()

if st.button(button_label, use_container_width=True):

    if not required_ok:
        st.error(
            "تمام ضروری معلومات درج کریں۔"
            if urdu else
            "Please fill in all required fields."
        )

    else:
        try:
            pdf = FPDF(format="A4")
            pdf.set_margins(15, 15, 15)
            pdf.set_auto_page_break(auto=True, margin=20)
            pdf.add_page()

            if urdu:

                font_path = Path(__file__).parent / "NotoNastaliqUrdu-Regular.ttf"

                if not font_path.exists():
                    st.error("NotoNastaliqUrdu-Regular.ttf file not found.")
                    st.stop()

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
                    align="R",
                    wrapmode="CHAR",
                    new_x="LMARGIN",
                    new_y="NEXT"
                )

                pdf.ln(5)
                pdf.set_font("Noto", size=13)

                for english_label, urdu_label, value in details:
                    pdf.multi_cell(
                        180, 20,
                        f"{urdu_label}: {value}",
                        align="R",
                        wrapmode="CHAR",
                        new_x="LMARGIN",
                        new_y="NEXT"
                    )
                    pdf.ln(2)

                pdf.ln(5)
                pdf.multi_cell(
                    180, 20,
                    "اہم نوٹ: یہ صرف ابتدائی مسودہ ہے۔ "
                    "دستخط یا استعمال سے پہلے پاکستانی وکیل سے "
                    "اس کا جائزہ ضرور کروائیں۔",
                    align="R",
                    wrapmode="CHAR",
                    new_x="LMARGIN",
                    new_y="NEXT"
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
                    new_x="LMARGIN",
                    new_y="NEXT"
                )

                pdf.ln(5)

                for english_label, urdu_label, value in details:

                    pdf.set_font("Helvetica", "B", 11)
                    pdf.multi_cell(
                        180, 7,
                        english_label + ":",
                        new_x="LMARGIN",
                        new_y="NEXT"
                    )

                    pdf.set_font("Helvetica", size=11)
                    pdf.multi_cell(
                        180, 7,
                        str(value),
                        new_x="LMARGIN",
                        new_y="NEXT"
                    )

                    pdf.ln(2)

                pdf.ln(5)
                pdf.set_font("Helvetica", size=10)

                pdf.multi_cell(
                    180, 7,
                    "Important: This is a preliminary draft only. "
                    "A qualified Pakistani lawyer should review "
                    "this document before signing or use.",
                    new_x="LMARGIN",
                    new_y="NEXT"
                )

                download_label = "Download English PDF"

            pdf_data = bytes(pdf.output())

            st.success(
                "PDF کامیابی سے تیار ہوگئی!"
                if urdu else
                "PDF generated successfully!"
            )

            st.download_button(
                label=download_label,
                data=pdf_data,
                file_name=filename,
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as error:
            st.error(f"PDF Error: {error}")


# ABOUT SECTION
st.markdown("""
<div class="info-card">
    <h3>About Lexora AI</h3>
    <p>
    Lexora AI is a Pakistan-focused legal document drafting
    application designed to help users prepare preliminary
    document drafts in English and Urdu.
    </p>
</div>
""", unsafe_allow_html=True)


# DISCLAIMER
st.warning(
    "Legal Disclaimer: Lexora AI creates preliminary document drafts only. "
    "It does not provide legal advice. Have every document reviewed "
    "by a qualified Pakistani lawyer before signing or use."
)


# FOOTER
st.markdown("""
<div class="footer">
    <h3>⚖️ Lexora AI</h3>
    <p>Pakistan Legal Document Generator</p>
    <p>English | اردو</p>
    <p>University Project - 2026</p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# LEXORA AI ASSISTANT - PROFESSIONAL CHATBOT
# Powered by Groq API + Streamlit
# =====================================================

import streamlit as st
import requests
import html

# ---------------- CONFIGURATION ----------------

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are Lexora AI, a helpful assistant for Pakistani legal documents.

Your responsibilities:
1. Help users understand Pakistani legal documents.
2. Explain legal terms in simple language.
3. Support Urdu, Roman Urdu and English.
4. Give clear and organized answers.
5. Never invent laws, sections or case citations.
6. If you are unsure, clearly say so.
7. Do not pretend to be a licensed lawyer.
8. Recommend consulting a qualified Pakistani lawyer
   for important legal decisions.
9. Keep answers relevant to Pakistan unless asked otherwise.
"""

# ---------------- PROFESSIONAL DESIGN ----------------

def lexora_chat_styles():

    st.markdown("""
    <style>

    :root {
        --navy: #101B32;
        --gold: #D4AF37;
        --white: #FFFFFF;
    }

    [data-testid="stSidebar"] {
        background: #101B32 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    .lexora-heading {
        text-align: center;
        font-size: clamp(22px, 5vw, 32px);
        font-weight: 800;
        color: #D4AF37;
        margin-bottom: 5px;
    }

    .lexora-subtitle {
        text-align: center;
        font-size: 14px;
        color: #64748B;
        margin-bottom: 20px;
    }

    .lexora-message {
        padding: 14px 16px;
        margin: 10px 0;
        border-radius: 14px;
        line-height: 1.7;
        overflow-wrap: anywhere;
        white-space: pre-wrap;
    }

    .lexora-user {
        background: #E8EDF5;
        color: #14213D;
        border-left: 4px solid #D4AF37;
    }

    .lexora-bot {
        background: #14213D;
        color: #FFFFFF;
        border-left: 4px solid #D4AF37;
    }

    .lexora-label {
        font-weight: bold;
        margin-bottom: 5px;
        color: #D4AF37;
    }

    [data-testid="stChatInput"] {
        border: 2px solid #D4AF37;
        border-radius: 14px;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
    }

    .stButton button {
        border-radius: 10px;
        font-weight: bold;
    }

    @media(max-width: 768px) {
        .lexora-message {
            padding: 12px;
            font-size: 16px;
        }

        .lexora-heading {
            font-size: 24px;
        }

        [data-testid="stChatInput"] textarea {
            font-size: 16px !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)


# ---------------- API FUNCTION ----------------

def get_lexora_response(messages):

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
                "temperature": 0.5,
                "max_tokens": 1500
            },
            timeout=90
        )

        response.raise_for_status()

        result = response.json()

        answer = result["choices"][0]["message"]["content"]

        if not answer or not answer.strip():
            return None, "AI ne empty response diya."

        return answer.strip(), None

    except requests.exceptions.Timeout:
        return None, "Request timeout. Dobara try karein."

    except requests.exceptions.HTTPError as error:
        try:
            details = response.json().get("error", {}).get("message", str(error))
        except Exception:
            details = str(error)

        return None, f"Groq API Error: {details}"

    except KeyError:
        return None, "GROQ_API_KEY Secrets mein check karein."

    except Exception as error:
        return None, f"Something went wrong: {error}"


# ---------------- MAIN CHATBOT ----------------

def lexora_chatbot():

    lexora_chat_styles()

    if "lexora_messages" not in st.session_state:
        st.session_state.lexora_messages = []

    # Header
    st.markdown(
        '<div class="lexora-heading">⚖️ Lexora AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="lexora-subtitle">'
        'Your Intelligent Pakistani Legal Document Assistant'
        '</div>',
        unsafe_allow_html=True
    )

    # Controls
    col1, col2 = st.columns([3, 1])

    with col1:
        st.caption("Ask your legal questions in Urdu or English.")

    with col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.lexora_messages = []
            st.rerun()

    # Welcome message
    if not st.session_state.lexora_messages:
        st.info(
            "Welcome to Lexora! 👋\n\n"
            "Ask me about legal notices, rent agreements, "
            "contracts and other Pakistani legal documents."
        )

    # Conversation history
    for message in st.session_state.lexora_messages:

        with st.chat_message(message["role"]):

            if message["role"] == "user":
                st.markdown(message["content"])
            else:
                st.markdown(message["content"])

    # User input
    question = st.chat_input(
        "Type your legal question here..."
    )

    if question and question.strip():

        question = question.strip()

        # Display user question
        st.session_state.lexora_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Keep recent conversation for context
        history = st.session_state.lexora_messages[-11:]

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ] + history

        # Generate response
        with st.chat_message("assistant"):

            with st.spinner("Lexora is thinking..."):

                answer, error = get_lexora_response(messages)

            if error:
                st.error(error)

                # Remove unanswered question so retry is clean
                st.session_state.lexora_messages.pop()

            else:
                st.markdown(answer)

                st.session_state.lexora_messages.append({
                    "role": "assistant",
                    "content": answer
                })


import streamlit as st
import requests
import html

# ==========================================
# LEXORA AI - PROFESSIONAL CHATBOT
# ==========================================

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are Lexora AI, a helpful Pakistani legal document assistant.

Your responsibilities:
- Explain Pakistani legal documents in simple language.
- Answer in Urdu, Roman Urdu or English.
- Help users understand legal notices, agreements and contracts.
- Give clear, organized and useful answers.
- Never invent laws, legal sections or case citations.
- If information is uncertain, clearly say so.
- Never claim to be a licensed lawyer.
- Recommend consulting a qualified Pakistani lawyer
  for important legal decisions.
"""

# ==========================================
# PROFESSIONAL CSS DESIGN
# ==========================================

def lexora_styles():

    st.markdown("""
    <style>

    .lexora-header {
        background: linear-gradient(135deg, #101B32, #243B60);
        padding: 25px 15px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 20px;
        border-bottom: 4px solid #D4AF37;
    }

    .lexora-title {
        color: #D4AF37;
        font-size: clamp(24px, 5vw, 34px);
        font-weight: 800;
        margin: 0;
    }

    .lexora-description {
        color: white;
        font-size: 14px;
        margin-top: 8px;
    }

    .lexora-info {
        background: #EDF2F8;
        color: #14213D;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
        line-height: 1.6;
    }

    .stChatMessage {
        border-radius: 14px;
        padding: 10px;
    }

    [data-testid="stChatInput"] {
        border: 2px solid #D4AF37;
        border-radius: 14px;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
    }

    .stButton button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
    }

    @media (max-width: 768px) {

        .lexora-header {
            padding: 18px 10px;
        }

        .lexora-description {
            font-size: 13px;
        }

        .stChatMessage {
            padding: 8px;
        }

        [data-testid="stChatInput"] textarea {
            font-size: 16px !important;
        }

    }

    </style>
    """, unsafe_allow_html=True)


# ==========================================
# GROQ API CONNECTION
# ==========================================

def get_lexora_answer(messages):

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
                "temperature": 0.5,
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


import streamlit as st
import requests
import html

# ==========================================
# LEXORA AI - PROFESSIONAL CHATBOT
# ==========================================

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are Lexora AI, a helpful Pakistani legal document assistant.

Your responsibilities:
- Explain Pakistani legal documents in simple language.
- Answer in Urdu, Roman Urdu or English.
- Help users understand legal notices, agreements and contracts.
- Give clear, organized and useful answers.
- Never invent laws, legal sections or case citations.
- If information is uncertain, clearly say so.
- Never claim to be a licensed lawyer.
- Recommend consulting a qualified Pakistani lawyer
  for important legal decisions.
"""

# ==========================================
# PROFESSIONAL CSS DESIGN
# ==========================================

def lexora_styles():

    st.markdown("""
    <style>

    .lexora-header {
        background: linear-gradient(135deg, #101B32, #243B60);
        padding: 25px 15px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 20px;
        border-bottom: 4px solid #D4AF37;
    }

    .lexora-title {
        color: #D4AF37;
        font-size: clamp(24px, 5vw, 34px);
        font-weight: 800;
        margin: 0;
    }

    .lexora-description {
        color: white;
        font-size: 14px;
        margin-top: 8px;
    }

    .lexora-info {
        background: #EDF2F8;
        color: #14213D;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
        line-height: 1.6;
    }

    .stChatMessage {
        border-radius: 14px;
        padding: 10px;
    }

    [data-testid="stChatInput"] {
        border: 2px solid #D4AF37;
        border-radius: 14px;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
    }

    .stButton button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
    }

    @media (max-width: 768px) {

        .lexora-header {
            padding: 18px 10px;
        }

        .lexora-description {
            font-size: 13px;
        }

        .stChatMessage {
            padding: 8px;
        }

        [data-testid="stChatInput"] textarea {
            font-size: 16px !important;
        }

    }

    </style>
    """, unsafe_allow_html=True)


# ==========================================
# GROQ API CONNECTION
# ==========================================

def get_lexora_answer(messages):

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
                "temperature": 0.5,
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


# ==========================================
# CHATBOT MAIN FUNCTION
# ==========================================

def lexora_chatbot():

    lexora_styles()

    if "lexora_chat" not in st.session_state:
        st.session_state.lexora_chat = []

    if "lexora_pending" not in st.session_state:
        st.session_state.lexora_pending = None

    # Header
    st.markdown("""
    <div class="lexora-header">
        <div class="lexora-title">⚖️ Lexora AI Assistant</div>
        <div class="lexora-description">
            Your Intelligent Pakistani Legal Document Assistant
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Information
    st.markdown("""
    <div class="lexora-info">
        👋 Welcome to Lexora AI!

        Ask questions about Pakistani legal documents,
        agreements, contracts and legal notices.

        You can communicate in Urdu, Roman Urdu or English.
    </div>
    """, unsafe_allow_html=True)

    # Toolbar
    col1, col2 = st.columns([3, 1])

    with col1:
        st.caption("💬 Your personal legal document assistant")

    with col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.lexora_chat = []
            st.session_state.lexora_pending = None
            st.rerun()

    # Suggested questions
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

                if st.button(
                    suggestion,
                    key=f"lexora_suggestion_{index}",
                    use_container_width=True
                ):
                    st.session_state.lexora_pending = suggestion
                    st.rerun()

    # Conversation display
    for message in st.session_state.lexora_chat:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    question = st.chat_input(
        "Type your legal question here..."
    )

    if question and question.strip():
        st.session_state.lexora_pending = question.strip()
        st.rerun()

    # Process question
    if st.session_state.lexora_pending:

        current_question = st.session_state.lexora_pending
        st.session_state.lexora_pending = None

        with st.chat_message("user"):
            st.markdown(current_question)

        history = st.session_state.lexora_chat[-10:]

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ] + history + [
            {
                "role": "user",
                "content": current_question
            }
        ]

        with st.chat_message("assistant"):

            with st.spinner("Lexora is thinking..."):

                answer, error = get_lexora_answer(messages)

            if error:
                st.error(error)

            else:

                st.markdown(answer)

                # Save conversation only after successful response
                st.session_state.lexora_chat.append({
                    "role": "user",
                    "content": current_question
                })

                st.session_state.lexora_chat.append({
                    "role": "assistant",
                    "content": answer
                })


# ==========================================
# RUN LEXORA CHATBOT
# ==========================================

lexora_chatbot()
# ===== LEXORA MOBILE TEXT VISIBILITY FIX =====

st.markdown("""
<style>

/* Main website text */
[data-testid="stAppViewContainer"] {
    color: #FFFFFF;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #14213D !important;
    -webkit-text-fill-color: #14213D !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 10px !important;
}

/* Input placeholder */
input::placeholder,
textarea::placeholder {
    color: #555555 !important;
    -webkit-text-fill-color: #555555 !important;
    opacity: 1 !important;
}

/* Labels */
.stTextInput label,
.stNumberInput label,
.stDateInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label,
.stCheckbox label {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background-color: #D4AF37 !important;
    color: #101B32 !important;
    font-weight: bold !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 45px !important;
}

/* Alerts and error messages */
[data-testid="stAlert"] {
    color: #14213D !important;
}

[data-testid="stAlert"] p {
    color: #14213D !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    color: #14213D !important;
    -webkit-text-fill-color: #14213D !important;
}

/* Mobile responsive */
@media screen and (max-width: 768px) {

    [data-testid="stAppViewContainer"] {
        width: 100% !important;
    }

    .stTextInput input,
    .stDateInput input,
    .stNumberInput input,
    .stTextArea textarea {
        font-size: 16px !important;
        min-height: 48px !important;
    }

    .stButton button,
    .stFormSubmitButton button {
        width: 100% !important;
        font-size: 16px !important;
    }

    [data-testid="stMarkdownContainer"] p {
        overflow-wrap: anywhere !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ===== END MOBILE VISIBILITY FIX =====
