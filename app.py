import streamlit as st
from fpdf import FPDF
from pathlib import Path

st.set_page_config(page_title="QanoonAI", page_icon="⚖️", layout="wide")

st.title("⚖️ QanoonAI")
st.subheader("Pakistan Legal Document Generator")

language = st.selectbox(
    "Select Language / زبان منتخب کریں",
    ["English", "اردو"]
)

urdu = language == "اردو"

if urdu:
    st.header("کرایہ نامہ تیار کریں")
    labels = {
        "landlord": "مالک مکان کا پورا نام",
        "tenant": "کرایہ دار کا پورا نام",
        "address": "جائیداد کا پتہ",
        "rent": "ماہانہ کرایہ (روپے)",
        "deposit": "ضمانتی رقم (روپے)",
        "payment": "کرایہ ادا کرنے کی تاریخ",
        "duration": "معاہدے کی مدت",
        "maintenance": "مرمت اور دیکھ بھال کی ذمہ داری",
        "termination": "معاہدہ ختم کرنے کی شرائط",
        "landlord_sign": "مالک مکان کے دستخط",
        "tenant_sign": "کرایہ دار کے دستخط",
        "witness1": "پہلے گواہ کا نام",
        "witness2": "دوسرے گواہ کا نام",
        "button": "اردو کرایہ نامہ تیار کریں"
    }
else:
    st.header("Rent Agreement Generator")
    labels = {
        "landlord": "Landlord Full Name",
        "tenant": "Tenant Full Name",
        "address": "Property Address",
        "rent": "Monthly Rent (PKR)",
        "deposit": "Security Deposit (PKR)",
        "payment": "Monthly Rent Payment Date",
        "duration": "Agreement Duration",
        "maintenance": "Maintenance Responsibilities",
        "termination": "Termination Conditions",
        "landlord_sign": "Landlord Signature",
        "tenant_sign": "Tenant Signature",
        "witness1": "First Witness Name",
        "witness2": "Second Witness Name",
        "button": "Generate English Rent Agreement"
    }

landlord = st.text_input(labels["landlord"])
tenant = st.text_input(labels["tenant"])
address = st.text_area(labels["address"])
rent = st.number_input(labels["rent"], min_value=0, step=1000)
deposit = st.number_input(labels["deposit"], min_value=0, step=1000)
payment = st.text_input(labels["payment"], placeholder="Example: 5th of every month")
duration = st.text_input(labels["duration"])
maintenance = st.text_area(labels["maintenance"])
termination = st.text_area(labels["termination"])

start_date_label = "معاہدے کی تاریخ آغاز" if urdu else "Agreement Start Date"
start_date = st.date_input(start_date_label)

st.subheader("دستخط اور گواہ" if urdu else "Signatures and Witnesses")

landlord_sign = st.text_input(labels["landlord_sign"])
tenant_sign = st.text_input(labels["tenant_sign"])
witness1 = st.text_input(labels["witness1"])
witness2 = st.text_input(labels["witness2"])

if st.button(labels["button"]):

    required = [landlord, tenant, address, duration]

    if not all(x.strip() for x in required) or rent <= 0:
        st.error("Please fill in the required details.")
    else:
        try:
            pdf = FPDF(format="A4")
            pdf.set_margins(15, 15, 15)
            pdf.set_auto_page_break(auto=True, margin=20)
            pdf.add_page()

            if not urdu:
                pdf.set_font("Helvetica", "B", 18)
                pdf.multi_cell(180, 12, "RENT AGREEMENT",
                               align="C", new_x="LMARGIN", new_y="NEXT")
                pdf.ln(5)

                details = [
                    ("Landlord", landlord),
                    ("Tenant", tenant),
                    ("Property Address", address),
                    ("Monthly Rent", f"PKR {rent}"),
                    ("Security Deposit", f"PKR {deposit}"),
                    ("Payment Date", payment or "Not specified"),
                    ("Agreement Duration", duration),
                    ("Start Date", str(start_date)),
                    ("Maintenance Responsibilities", maintenance or "Not specified"),
                    ("Termination Conditions", termination or "Not specified"),
                    ("Landlord Signature", landlord_sign or "________________"),
                    ("Tenant Signature", tenant_sign or "________________"),
                    ("First Witness", witness1 or "________________"),
                    ("Second Witness", witness2 or "________________")
                ]

                for label, value in details:
                    pdf.set_font("Helvetica", "B", 11)
                    pdf.multi_cell(180, 7, label + ":",
                                   new_x="LMARGIN", new_y="NEXT")
                    pdf.set_font("Helvetica", size=11)
                    pdf.multi_cell(180, 7, str(value),
                                   new_x="LMARGIN", new_y="NEXT")
                    pdf.ln(2)

                pdf.ln(5)
                pdf.set_font("Helvetica", size=10)
                pdf.multi_cell(
                    180, 7,
                    "Important: This is a preliminary draft only. "
                    "A qualified Pakistani lawyer should review it "
                    "before signing or use.",
                    new_x="LMARGIN", new_y="NEXT"
                )

                filename = "QanoonAI_English_Rent_Agreement.pdf"
                download_label = "Download English PDF"

            else:
                font_path = Path(__file__).parent / "NotoNastaliqUrdu-Regular.ttf"

                if not font_path.exists():
                    st.error("Urdu font file not found in qanoon folder.")
                    st.stop()

                pdf.add_font("Noto", fname=str(font_path))
                pdf.set_text_shaping(
                    use_shaping_engine=True,
                    direction="rtl",
                    script="arab",
                    language="urd"
                )

                pdf.set_font("Noto", size=18)
                pdf.multi_cell(180, 20, "کرایہ نامہ", align="R",
                               wrapmode="CHAR",
                               new_x="LMARGIN", new_y="NEXT")
                pdf.ln(5)
                pdf.set_font("Noto", size=13)

                details = [
                    "مالک مکان: " + landlord,
                    "کرایہ دار: " + tenant,
                    "جائیداد کا پتہ: " + address,
                    "ماہانہ کرایہ: " + str(rent) + " روپے",
                    "ضمانتی رقم: " + str(deposit) + " روپے",
                    "کرایہ ادا کرنے کی تاریخ: " + (payment or "متعین نہیں"),
                    "معاہدے کی مدت: " + duration,
                    "معاہدے کی تاریخ آغاز: " + str(start_date),
                    "مرمت اور دیکھ بھال: " + (maintenance or "متعین نہیں"),
                    "معاہدہ ختم کرنے کی شرائط: " + (termination or "متعین نہیں"),
                    "مالک مکان کے دستخط: " + (landlord_sign or "________________"),
                    "کرایہ دار کے دستخط: " + (tenant_sign or "________________"),
                    "پہلا گواہ: " + (witness1 or "________________"),
                    "دوسرا گواہ: " + (witness2 or "________________")
                ]

                for detail in details:
                    pdf.multi_cell(180, 20, detail, align="R",
                                   wrapmode="CHAR",
                                   new_x="LMARGIN", new_y="NEXT")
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

                filename = "QanoonAI_Urdu_Rent_Agreement.pdf"
                download_label = "Download Urdu PDF"

            pdf_data = bytes(pdf.output())

            st.success("Rent Agreement PDF generated successfully!")

            st.download_button(
                label=download_label,
                data=pdf_data,
                file_name=filename,
                mime="application/pdf"
            )

        except Exception as error:
            st.error(f"PDF Error: {error}")



\# ===== Lexora AI Chatbot =====
import requests
import streamlit as st

def lexora_chatbot():
    st.sidebar.header("💬 Lexora Assistant")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    with st.sidebar.form("chat_form", clear_on_submit=True):
        question = st.text_input("Apna sawal likhein")
        send = st.form_submit_button("Send")

    if send and question:
        st.session_state.chat.append({"role": "user", "content": question})
        system = {
            "role": "system",
            "content": "You are Lexora AI's helper for Pakistani legal documents. "
                       "Reply simply in the user's language. Never invent laws, "
                       "sections or case citations. Advise consulting a lawyer."
        }
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
                json={
                    "model": "openai/gpt-oss-120b",
                    "messages": [system] + st.session_state.chat[-6:],
                },
                timeout=60,
            )
            response.raise_for_status()
            answer = response.json()["choices"][0]["message"]["content"]
            st.session_state.chat.append({"role": "assistant", "content": answer})
        except Exception as e:
            st.sidebar.error(f"Error: {e}")

    for message in st.session_state.chat:
        name = "Aap" if message["role"] == "user" else "Lexora"
        st.sidebar.markdown(f"**{name}:** {message['content']}")

lexora_chatbot()
