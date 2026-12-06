import re
import uuid
from contextlib import contextmanager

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

/* ---------- Base ---------- */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
  background:#0E1624 !important;
  color:#F2F6FB !important;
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

/* FIX: font sirf text elements par. "span" par NAHI, warna Streamlit ke
   Material icons (expander arrow) toot jate hain aur "_arrow_right" text dikhta hai. */
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1,
.stApp h2, .stApp h3, .stApp h4 {
  font-family:Inter,"Segoe UI",Arial,sans-serif;
}

/* FIX: icons ko hamesha unka apna icon font do */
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

/* ---------- Hero ---------- */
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

/* ---------- Cards ---------- */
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

/* ---------- Disclaimer ---------- */
.disclaimer {
 background:#2A2415;border:1px solid #5A4A24;border-left:4px solid #D4B062;
 border-radius:12px;padding:16px 18px;color:#F3E8CE !important;
 font-size:14px;line-height:1.7;margin:8px 0 18px;
}
.disclaimer b {color:#FFFFFF !important;}

/* ---------- Navigation radio (no dots) ---------- */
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

/* ---------- Inputs ---------- */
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

/* ---------- Buttons ---------- */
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

/* ---------- Expanders & chat ---------- */
[data-testid="stExpander"] details {
  background:#162235 !important;border:1px solid #2D3F5A !important;border-radius:12px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {color:#FFFFFF !important;font-weight:750 !important;}
[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stExpander"] span {color:#E3EAF3 !important;}
/* FIX (final): expander ka broken icon text ("_arrow_right") poori tarah chhupao
   aur uski jagah apna simple arrow lagao jo kisi icon font par depend nahi karta */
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

/* ---------- Alerts ---------- */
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

/* ---------- Preview & footer ---------- */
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
# PDF DOCUMENTS  (PREMIUM DESIGN)
# =========================================================
DOC_TITLES_UR = {
    "Rent Agreement": "کرایہ نامہ",
    "Affidavit": "حلف نامہ",
    "Legal Notice": "قانونی نوٹس",
}

# --- Brand palette -------------------------------------------------
PDF_NAVY = (14, 30, 56)
PDF_GOLD = (197, 160, 72)
PDF_GOLD_D = (150, 114, 34)      # darker gold for small text on white
PDF_GOLD_L = (232, 213, 160)
PDF_TEXT = (34, 44, 60)
PDF_GREY = (104, 114, 130)
PDF_PANEL = (249, 250, 252)
PDF_LINE = (214, 219, 228)
PDF_WATERMARK = (238, 240, 245)
PDF_WHITE = (255, 255, 255)

# Line-wrap mode for Urdu paragraphs. "WORD" keeps Urdu words intact.
# If your fpdf2 version breaks Urdu lines badly, change this to "CHAR".
URDU_WRAP = "WORD"

# role -> (urdu font spec, english font spec, colour, urdu line height, english line height)
PDF_ROLES = {
    "body":   (("Noto", "", 12),   ("Times", "", 11.5),    PDF_TEXT,   16.0, 6.2),
    "bold":   (("Noto", "", 12.5), ("Times", "B", 11.5),   PDF_NAVY,   16.0, 6.2),
    "label":  (("Noto", "", 9.5),  ("Helvetica", "B", 6.8), PDF_GREY,  12.0, 4.0),
    "small":  (("Noto", "", 9.5),  ("Helvetica", "", 8),   PDF_GREY,   12.0, 4.6),
    "h2":     (("Noto", "", 15),   ("Times", "B", 13.5),   PDF_NAVY,   20.0, 8.0),
    "ctitle": (("Noto", "", 11),   ("Helvetica", "B", 7.5), PDF_GOLD_D, 14.0, 5.0),
    "title":  (("Noto", "", 26),   ("Times", "B", 23),     PDF_NAVY,   34.0, 12.0),
    "banner": (("Noto", "", 13),   ("Times", "B", 12),     PDF_WHITE,  17.0, 6.5),
}


def _blank(value):
    """True for empty values and for the '________' placeholder."""
    return not value or not str(value).strip().strip("_").strip()


def _is_ascii(value):
    try:
        str(value).encode("ascii")
        return True
    except UnicodeEncodeError:
        return False


def _paras(text):
    parts = [p.strip() for p in re.split(r"[\r\n]+", str(text)) if p.strip()]
    return parts or [str(text).strip()]


class LexoraPDF(FPDF):
    """Branded PDF with cover page, header/footer, watermark and layout helpers."""

    def __init__(self, urdu, doc_type, ref_id):
        super().__init__(format="A4")
        self.lx_urdu = bool(urdu)
        self.lx_type = doc_type
        self.lx_ref = ref_id
        self.lx_side = "R" if self.lx_urdu else "L"
        self.lx_just = "R" if self.lx_urdu else "J"
        self.set_margins(18, 32, 18)
        self.set_auto_page_break(auto=True, margin=24)
        self.alias_nb_pages()
        self.set_title(f"Lexora AI - {doc_type}")
        self.set_author("Lexora AI")
        self.set_creator("Lexora AI - Pakistan Legal Documents")
        self.set_subject(f"{doc_type} - preliminary draft")

        if self.lx_urdu:
            font_path = Path(__file__).resolve().parent / "NotoNastaliqUrdu-Regular.ttf"
            if not font_path.is_file():
                raise FileNotFoundError(
                    "Urdu font file missing. Place NotoNastaliqUrdu-Regular.ttf "
                    "in the same folder as app.py."
                )
            self.add_font("Noto", fname=str(font_path))
            if not hasattr(self, "set_text_shaping"):
                raise RuntimeError(
                    "Urdu shaping is unavailable. Install fpdf2 and uharfbuzz (see requirements.txt)."
                )
            try:
                self._shape(True)
            except Exception as exc:
                raise RuntimeError(
                    "Urdu shaping could not start. Check fpdf2, uharfbuzz and the Urdu font."
                ) from exc

    # ---------- low-level helpers ----------
    def _shape(self, on):
        if not self.lx_urdu:
            return
        if on:
            self.set_text_shaping(use_shaping_engine=True, direction="rtl",
                                  script="arab", language="urd")
        else:
            self.set_text_shaping(use_shaping_engine=False)

    @contextmanager
    def x_lat(self):
        """Temporarily render Latin text (core fonts) with shaping switched off."""
        fam, sty, size = self.font_family, self.font_style, self.font_size_pt
        self._shape(False)
        try:
            yield
        finally:
            self._shape(True)
            if fam:
                self.set_font(fam, sty, size)

    def x_txt(self, value):
        return str(value) if self.lx_urdu else latin_text(value)

    def x_lab(self, value):
        value = self.x_txt(value)
        return value if self.lx_urdu else value.upper()

    def x_set(self, role):
        urdu_spec, eng_spec, colour, lh_u, lh_e = PDF_ROLES[role]
        fam, sty, size = urdu_spec if self.lx_urdu else eng_spec
        self.set_font(fam, sty, size)
        self.set_text_color(*colour)

    def x_lh(self, role):
        spec = PDF_ROLES[role]
        return spec[3] if self.lx_urdu else spec[4]

    def x_fit(self, text, width):
        text = str(text)
        if self.get_string_width(text) <= width:
            return text
        while len(text) > 1 and self.get_string_width(text + "...") > width:
            text = text[:-1]
        return text + "..."

    def x_lines(self, text, width, lh):
        """Number of lines multi_cell would use (no page breaks, no cursor change)."""
        wrap = URDU_WRAP if self.lx_urdu else "WORD"
        x0, y0 = self.get_x(), self.get_y()
        auto = self.auto_page_break
        self.set_auto_page_break(False)
        try:
            try:
                res = self.multi_cell(width, lh, text, align=self.lx_side, wrapmode=wrap,
                                      dry_run=True, output="LINES")
                return max(1, len(res))
            except Exception:
                try:
                    res = self.multi_cell(width, lh, text, align=self.lx_side,
                                          wrapmode=wrap, split_only=True)
                    return max(1, len(res))
                except Exception:
                    return max(1, int(self.get_string_width(text) / max(width, 1)) + 1)
        finally:
            self.set_auto_page_break(auto, margin=24)
            self.set_xy(x0, y0)

    # ---------- branding ----------
    def x_logo(self, cx, y, s=1.0, colour=PDF_GOLD):
        """Legal scales icon drawn with vector shapes."""
        self.set_draw_color(*colour)
        self.set_fill_color(*colour)
        self.set_line_width(0.45 * s)
        self.line(cx, y, cx, y + 12 * s)                                # pillar
        self.line(cx - 6 * s, y + 2.5 * s, cx + 6 * s, y + 2.5 * s)     # beam
        self.rect(cx - 3 * s, y + 12 * s, 6 * s, 1.3 * s, style="F")    # base
        self.ellipse(cx - 1 * s, y - 1.6 * s, 2 * s, 2 * s, style="F")  # finial
        for sign in (-1, 1):
            px = cx + sign * 6 * s
            self.line(px, y + 2.5 * s, px - 2.6 * s, y + 7 * s)
            self.line(px, y + 2.5 * s, px + 2.6 * s, y + 7 * s)
            self.polygon([(px - 3.2 * s, y + 7 * s), (px + 3.2 * s, y + 7 * s),
                          (px + 1.9 * s, y + 8.8 * s), (px - 1.9 * s, y + 8.8 * s)],
                         style="F")
        self.set_line_width(0.2)

    def x_diamond_rule(self, cx, y, half=45):
        self.set_draw_color(*PDF_GOLD)
        self.set_fill_color(*PDF_GOLD)
        self.set_line_width(0.5)
        self.line(cx - half, y, cx - 5, y)
        self.line(cx + 5, y, cx + half, y)
        self.polygon([(cx, y - 2), (cx + 2, y), (cx, y + 2), (cx - 2, y)], style="F")
        self.set_line_width(0.2)

    def header(self):
        if self.page_no() == 1:      # cover page has its own artwork
            return
        with self.x_lat():
            # subtle diagonal watermark (drawn first, sits under the content)
            with self.rotation(40, x=self.w / 2, y=self.h / 2):
                self.set_font("Helvetica", "B", 62)
                self.set_text_color(*PDF_WATERMARK)
                label = "LEXORA AI"
                self.text(self.w / 2 - self.get_string_width(label) / 2, self.h / 2, label)
            # brand band
            self.set_fill_color(*PDF_NAVY)
            self.rect(0, 0, self.w, 22, style="F")
            self.set_fill_color(*PDF_GOLD)
            self.rect(0, 22, self.w, 1.1, style="F")
            self.x_logo(26, 6.5, 0.75)
            self.set_font("Helvetica", "B", 13)
            self.set_text_color(*PDF_WHITE)
            self.set_xy(35, 5.5)
            self.cell(70, 6, "LEXORA AI")
            self.set_font("Helvetica", "", 6.5)
            self.set_text_color(*PDF_GOLD_L)
            self.set_xy(35, 12)
            self.cell(70, 4, "PAKISTAN LEGAL DOCUMENTS")
            self.set_font("Helvetica", "B", 8.5)
            self.set_text_color(*PDF_GOLD)
            self.set_xy(100, 6)
            self.cell(92, 5, latin_text(self.lx_type).upper(), align="R")
            self.set_font("Helvetica", "", 7)
            self.set_text_color(200, 208, 222)
            self.set_xy(100, 12)
            self.cell(92, 4, "REF: " + self.lx_ref, align="R")
        self.set_xy(self.l_margin, self.t_margin)

    def footer(self):
        if self.page_no() == 1:
            return
        with self.x_lat():
            y = self.h - 16
            self.set_draw_color(*PDF_GOLD)
            self.set_line_width(0.4)
            self.line(self.l_margin, y, self.w - self.r_margin, y)
            self.set_font("Helvetica", "", 7.5)
            self.set_text_color(*PDF_GREY)
            self.set_xy(self.l_margin, y + 2)
            self.cell(84, 5, "Lexora AI  |  Preliminary draft - lawyer review recommended")
            self.set_xy(104, y + 2)
            self.cell(88, 5, f"Page {self.page_no()} of {{nb}}", align="R")
            self.set_line_width(0.2)

    # ---------- cover page ----------
    def x_cover(self, title_en, rows):
        """rows: list of (label_en, label_ur, value, is_latin)."""
        u = self.lx_urdu
        self.set_auto_page_break(False)
        self.add_page()
        self.set_fill_color(*PDF_NAVY)
        self.rect(0, 0, self.w, self.h, style="F")
        self.set_draw_color(*PDF_GOLD)
        self.set_line_width(0.9)
        self.rect(9, 9, 192, 279)
        self.set_line_width(0.25)
        self.rect(12, 12, 186, 273)

        self.x_logo(105, 30, 2.0)
        with self.x_lat():
            self.set_font("Helvetica", "B", 32)
            self.set_text_color(*PDF_WHITE)
            self.set_xy(0, 66)
            self.cell(210, 14, "LEXORA AI", align="C")
            self.set_font("Helvetica", "", 9)
            self.set_text_color(*PDF_GOLD_L)
            self.set_xy(0, 82)
            self.cell(210, 5, "PAKISTAN LEGAL DOCUMENTS", align="C")
        self.x_diamond_rule(105, 95, 45)

        # category + title
        if u:
            self.set_font("Noto", "", 12)
            self.set_text_color(*PDF_GOLD)
            self.set_xy(0, 101)
            self.cell(210, 12, "قانونی دستاویز", align="C")
            self.set_font("Noto", "", 32)
            self.set_text_color(*PDF_WHITE)
            self.set_xy(0, 112)
            self.cell(210, 34, DOC_TITLES_UR[self.lx_type], align="C")
        else:
            with self.x_lat():
                self.set_font("Helvetica", "B", 8.5)
                self.set_text_color(*PDF_GOLD)
                self.set_xy(0, 103)
                self.cell(210, 5, "LEGAL DOCUMENT", align="C")
                self.set_font("Times", "B", 30)
                self.set_text_color(*PDF_WHITE)
                self.set_xy(0, 114)
                self.cell(210, 16, title_en, align="C")

        # white information card
        rh = 13 if u else 11
        card_y, card_x, card_w = 154, 26, 158
        card_h = len(rows) * rh + 8
        self.set_fill_color(*PDF_WHITE)
        self.rect(card_x, card_y, card_w, card_h, style="F")
        self.set_fill_color(*PDF_GOLD)
        self.rect(card_x, card_y, card_w, 1.6, style="F")

        for i, (lab_en, lab_ur, value, latin) in enumerate(rows):
            ry = card_y + 4 + i * rh
            if u:
                self.set_font("Noto", "", 10)
                self.set_text_color(*PDF_GREY)
                self.set_xy(115, ry)
                self.cell(62, rh, lab_ur, align="R")
            else:
                self.set_font("Helvetica", "B", 7)
                self.set_text_color(*PDF_GREY)
                self.set_xy(33, ry)
                self.cell(62, rh, lab_en.upper())
            if latin:
                with self.x_lat():
                    self.set_font("Helvetica", "B", 10)
                    self.set_text_color(*PDF_NAVY)
                    text = self.x_fit(latin_text(value), 78)
                    self.set_xy(33 if u else 97, ry)
                    self.cell(80 if not u else 80, rh, text, align="R" if u else "L")
            else:
                if u:
                    self.set_font("Noto", "", 11.5)
                else:
                    self.set_font("Times", "B", 11.5)
                self.set_text_color(*PDF_NAVY)
                text = self.x_fit(self.x_txt(value), 78)
                self.set_xy(33 if u else 97, ry)
                self.cell(80, rh, text, align="R" if u else "L")
            if i < len(rows) - 1:
                self.set_draw_color(*PDF_LINE)
                self.set_line_width(0.2)
                self.line(33, ry + rh, 177, ry + rh)

        # disclaimer
        self.set_text_color(196, 205, 220)
        if u:
            self.set_font("Noto", "", 9)
            self.set_xy(30, card_y + card_h + 8)
            self.multi_cell(150, 11,
                            "یہ ابتدائی مسودہ ہے؛ دستخط سے پہلے پاکستانی وکیل سے جائزہ ضرور لیں۔",
                            align="C", wrapmode=URDU_WRAP, new_x="LMARGIN", new_y="NEXT")
        else:
            self.set_font("Helvetica", "", 7.5)
            self.set_xy(30, card_y + card_h + 8)
            self.multi_cell(150, 4.2,
                            "This document is a preliminary draft generated by Lexora AI. It is not "
                            "legal advice. Please have it reviewed by a qualified Pakistani lawyer "
                            "before signing or use.",
                            align="C", new_x="LMARGIN", new_y="NEXT")
        with self.x_lat():
            self.set_font("Helvetica", "", 7)
            self.set_text_color(*PDF_GOLD)
            self.set_xy(0, 278)
            self.cell(210, 4, "Generated by Lexora AI", align="C")

        self.set_auto_page_break(True, margin=24)

    # ---------- content blocks ----------
    def x_title(self, title, subtitle):
        self.x_set("title")
        self.set_x(self.l_margin)
        self.cell(self.epw, self.x_lh("title"), self.x_txt(title), align="C",
                  new_x="LMARGIN", new_y="NEXT")
        y = self.get_y() + 1.5
        self.x_diamond_rule(self.w / 2, y, 48)
        self.set_xy(self.l_margin, y + 3.5)
        self.x_set("small")
        self.multi_cell(self.epw, self.x_lh("small"), self.x_txt(subtitle), align="C",
                        wrapmode=URDU_WRAP if self.lx_urdu else "WORD",
                        new_x="LMARGIN", new_y="NEXT")
        self.ln(5)

    def x_meta(self, items):
        """Light info strip. items: list of (label, latin_value)."""
        u = self.lx_urdu
        n = len(items)
        w = self.epw / n
        self.x_set("label")
        llh = self.x_lh("label")
        H = llh + 6 + 5
        if self.will_page_break(H + 4):
            self.add_page()
        y = self.get_y()
        self.set_fill_color(*PDF_PANEL)
        self.set_draw_color(*PDF_LINE)
        self.set_line_width(0.25)
        self.rect(self.l_margin, y, self.epw, H, style="DF")
        for i, (label, value) in enumerate(items):
            col = (n - 1 - i) if u else i
            x = self.l_margin + col * w
            self.x_set("label")
            self.set_xy(x + 4, y + 2)
            self.cell(w - 8, llh, self.x_lab(label), align=self.lx_side)
            with self.x_lat():
                self.set_font("Helvetica", "B", 9)
                self.set_text_color(*PDF_NAVY)
                self.set_xy(x + 4, y + 2 + llh)
                self.cell(w - 8, 6, latin_text(value), align=self.lx_side)
        self.set_xy(self.l_margin, y + H + 5)

    def x_section(self, num, en, ur, keep=34):
        u = self.lx_urdu
        text = self.x_txt(ur if u else en)
        self.x_set("h2")
        lh = self.x_lh("h2") + 1
        if self.will_page_break(lh + keep):
            self.add_page()
        else:
            self.ln(2.5)
        y = self.get_y()
        chip = 7.5
        left, right = self.l_margin, self.w - self.r_margin
        cx = right - chip if u else left
        cy = y + (lh - chip) / 2
        self.set_fill_color(*PDF_NAVY)
        self.rect(cx, cy, chip, chip, style="F")
        with self.x_lat():
            self.set_font("Helvetica", "B", 9)
            self.set_text_color(*PDF_GOLD_L)
            self.set_xy(cx, cy)
            self.cell(chip, chip, str(num), align="C")
        self.x_set("h2")
        tw = self.epw - chip - 3
        if u:
            self.set_xy(left, y)
            self.cell(tw, lh, text, align="R")
        else:
            self.set_xy(left + chip + 3, y)
            self.cell(tw, lh, text.upper(), align="L")
        line_y = y + lh + 0.6
        self.set_draw_color(*PDF_GOLD)
        self.set_line_width(0.35)
        self.line(left, line_y, right, line_y)
        self.set_line_width(0.2)
        self.set_xy(left, line_y + 3)

    def x_para(self, text, role="body", gap=2.5, align=None):
        text = self.x_txt(text)
        self.x_set(role)
        lh = self.x_lh(role)
        height = self.x_lines(text, self.epw, lh) * lh
        if height < 70 and self.will_page_break(height):
            self.add_page()
            self.x_set(role)
        self.set_x(self.l_margin)
        self.multi_cell(self.epw, lh, text, align=align or self.lx_just,
                        wrapmode=URDU_WRAP if self.lx_urdu else "WORD",
                        new_x="LMARGIN", new_y="NEXT")
        self.ln(gap)

    def x_clause(self, num, text, gap=2.4):
        """Numbered clause with hanging number."""
        u = self.lx_urdu
        text = self.x_txt(text)
        self.x_set("body")
        lh = self.x_lh("body")
        tw = self.epw - 11
        height = self.x_lines(text, tw, lh) * lh
        if height < 70 and self.will_page_break(height):
            self.add_page()
        y = self.get_y()
        with self.x_lat():
            self.set_font("Helvetica", "B", 9.5)
            self.set_text_color(*PDF_GOLD_D)
            if u:
                self.set_xy(self.w - self.r_margin - 10, y + 3)
                self.cell(10, 5, str(num), align="R")
            else:
                self.set_xy(self.l_margin, y + 0.7)
                self.cell(10, 5, str(num))
        self.x_set("body")
        self.set_xy(self.l_margin if u else self.l_margin + 11, y)
        self.multi_cell(tw, lh, text, align=self.lx_just,
                        wrapmode=URDU_WRAP if u else "WORD",
                        new_x="LMARGIN", new_y="NEXT")
        self.ln(gap)

    def x_clauses(self, prefix, paragraphs):
        for i, text in enumerate(paragraphs, 1):
            self.x_clause(f"{prefix}.{i}" if prefix else f"{i}.", text)

    # ---- cards ----
    def _card_height(self, width, rows):
        inner = width - 10
        h = 3 + self.x_lh("ctitle") + 1.2
        for label, value in rows:
            self.x_set("label")
            h += self.x_lh("label")
            self.x_set("body")
            h += self.x_lines(self.x_txt(value), inner, self.x_lh("body")) * self.x_lh("body") + 1.5
        return h + 2.5

    def _draw_card(self, x, y, w, h, title, rows):
        u = self.lx_urdu
        self.set_fill_color(*PDF_PANEL)
        self.set_draw_color(*PDF_LINE)
        self.set_line_width(0.25)
        self.rect(x, y, w, h, style="DF")
        self.set_fill_color(*PDF_GOLD)
        self.rect(x + w - 1.5 if u else x, y, 1.5, h, style="F")
        inner = w - 10
        cy = y + 3
        self.x_set("ctitle")
        self.set_xy(x + 5, cy)
        self.cell(inner, self.x_lh("ctitle"), self.x_lab(title), align=self.lx_side)
        cy += self.x_lh("ctitle") + 1.2
        for label, value in rows:
            self.x_set("label")
            self.set_xy(x + 5, cy)
            self.cell(inner, self.x_lh("label"), self.x_lab(label), align=self.lx_side)
            cy += self.x_lh("label")
            self.x_set("body")
            self.set_xy(x + 5, cy)
            self.multi_cell(inner, self.x_lh("body"), self.x_txt(value), align=self.lx_side,
                            wrapmode=URDU_WRAP if u else "WORD",
                            new_x="LMARGIN", new_y="NEXT")
            cy = self.get_y() + 1.5

    def x_cards(self, cards):
        """cards: list of 1-2 (title, rows) shown side by side."""
        u = self.lx_urdu
        gap = 6
        n = len(cards)
        w = (self.epw - gap * (n - 1)) / n
        heights = [self._card_height(w, rows) for _, rows in cards]
        H = max(heights)
        if self.will_page_break(H + 4):
            self.add_page()
        y = self.get_y()
        for i, (title, rows) in enumerate(cards):
            col = (n - 1 - i) if u else i
            self._draw_card(self.l_margin + col * (w + gap), y, w, H, title, rows)
        self.set_xy(self.l_margin, y + H + 4)

    def x_banner(self, label, text):
        u = self.lx_urdu
        text = self.x_txt(text)
        self.x_set("banner")
        lh = self.x_lh("banner")
        inner = self.epw - 14
        self.set_x(self.l_margin)
        lines = self.x_lines(text, inner, lh)
        self.x_set("label")
        llh = self.x_lh("label")
        H = llh + lines * lh + 7
        if self.will_page_break(H + 4):
            self.add_page()
        y = self.get_y()
        self.set_fill_color(*PDF_NAVY)
        self.rect(self.l_margin, y, self.epw, H, style="F")
        self.set_fill_color(*PDF_GOLD)
        self.rect(self.w - self.r_margin - 1.8 if u else self.l_margin, y, 1.8, H, style="F")
        self.set_font("Noto", "", 9.5) if u else self.set_font("Helvetica", "B", 6.8)
        self.set_text_color(*PDF_GOLD_L)
        self.set_xy(self.l_margin + 7, y + 2.5)
        self.cell(inner, llh, self.x_lab(label), align=self.lx_side)
        self.x_set("banner")
        self.set_xy(self.l_margin + 7, y + 2.5 + llh)
        self.multi_cell(inner, lh, text, align=self.lx_side,
                        wrapmode=URDU_WRAP if u else "WORD",
                        new_x="LMARGIN", new_y="NEXT")
        self.set_xy(self.l_margin, y + H + 5)

    # ---- signatures / fields ----
    def x_sign_row(self, blocks, space=18):
        """blocks: list of (caption, name_below, text_above). Draws a row of lines."""
        u = self.lx_urdu
        n = len(blocks)
        gap = 9
        w = (self.epw - gap * (n - 1)) / n
        self.x_set("label")
        clh = self.x_lh("label")
        self.x_set("bold")
        nlh = self.x_lh("bold")
        if any(not _blank(b[2]) for b in blocks):
            space = max(space, nlh + 1)
        has_below = any(not _blank(b[1]) for b in blocks)
        H = space + 1 + clh + (nlh + 1 if has_below else 0) + 2
        if self.will_page_break(H + 3):
            self.add_page()
        y = self.get_y()
        for i, (caption, below, above) in enumerate(blocks):
            col = (n - 1 - i) if u else i
            x = self.l_margin + col * (w + gap)
            if not _blank(above):
                above = str(above)
                if u and _is_ascii(above):
                    with self.x_lat():
                        self.set_font("Helvetica", "B", 10)
                        self.set_text_color(*PDF_NAVY)
                        self.set_xy(x, y + space - nlh)
                        self.cell(w, nlh, above, align=self.lx_side)
                else:
                    self.x_set("bold")
                    self.set_xy(x, y + space - nlh)
                    self.cell(w, nlh, self.x_fit(self.x_txt(above), w), align=self.lx_side)
            self.set_draw_color(*PDF_NAVY)
            self.set_line_width(0.3)
            self.line(x, y + space, x + w, y + space)
            self.x_set("label")
            self.set_xy(x, y + space + 1)
            self.cell(w, clh, self.x_lab(caption), align=self.lx_side)
            if not _blank(below):
                self.x_set("bold")
                self.set_xy(x, y + space + 1 + clh)
                self.cell(w, nlh, self.x_fit(self.x_txt(below), w), align=self.lx_side)
        self.set_line_width(0.2)
        self.set_xy(self.l_margin, y + H + 3)

    def x_thumb_and_sign(self, cap_thumb, cap_sign, name):
        u = self.lx_urdu
        box_w, box_h = 38, 38
        self.x_set("label")
        clh = self.x_lh("label")
        H = box_h + clh + 6
        if self.will_page_break(H + 3):
            self.add_page()
        y = self.get_y()
        left, right = self.l_margin, self.w - self.r_margin
        bx = right - box_w if u else left
        self.set_draw_color(*PDF_GOLD)
        self.set_line_width(0.4)
        self.rect(bx, y, box_w, box_h)
        self.x_set("label")
        self.set_xy(bx, y + box_h + 1)
        self.cell(box_w, clh, self.x_lab(cap_thumb), align="C")
        sx0 = left if u else left + box_w + 14
        sx1 = right - box_w - 14 if u else right
        self.set_draw_color(*PDF_NAVY)
        self.set_line_width(0.3)
        self.line(sx0, y + 30, sx1, y + 30)
        self.x_set("label")
        self.set_xy(sx0, y + 31)
        self.cell(sx1 - sx0, clh, self.x_lab(cap_sign), align=self.lx_side)
        if not _blank(name):
            self.x_set("bold")
            self.set_xy(sx0, y + 31 + clh)
            self.cell(sx1 - sx0, self.x_lh("bold"),
                      self.x_fit(self.x_txt(name), sx1 - sx0), align=self.lx_side)
        self.set_line_width(0.2)
        self.set_xy(left, y + H + 4)


# ---------------------------------------------------------
# Document templates
# ---------------------------------------------------------
def _tpl_notice(p, v, ref, today):
    u = p.lx_urdu
    T = (lambda en, ur: ur if u else en)
    days = v("Reply Period")

    p.x_title(T("Legal Notice", "قانونی نوٹس"),
              T("Formal notice issued under the applicable laws of Pakistan",
                "پاکستان کے مروجہ قوانین کے تحت جاری کردہ باضابطہ نوٹس"))
    p.x_meta([(T("Reference No.", "حوالہ نمبر"), ref),
              (T("Date of Notice", "نوٹس کی تاریخ"), v("Notice Date"))])
    p.x_cards([
        (T("From (Sender)", "نوٹس بھیجنے والا"),
         [(T("Name", "نام"), v("Sender Name")), (T("Address", "پتہ"), v("Sender Address"))]),
        (T("To (Recipient)", "نوٹس وصول کنندہ"),
         [(T("Name", "نام"), v("Receiver Name")), (T("Address", "پتہ"), v("Receiver Address"))]),
    ])
    p.x_banner(T("Subject", "موضوع"), v("Subject"))
    p.x_para(T("Sir / Madam,", "محترم/محترمہ،"), role="bold", gap=1.5)
    p.x_para(T(
        f"TAKE NOTICE that I, {v('Sender Name')}, hereby serve upon you, {v('Receiver Name')}, "
        "this legal notice on the facts and grounds stated below:",
        f"بذریعہ ہذا، میں {v('Sender Name')} آپ {v('Receiver Name')} کو درج ذیل حقائق اور "
        "قانونی بنیادوں پر یہ قانونی نوٹس بھیجتا/بھیجتی ہوں:"))

    p.x_section(1, "Facts and Legal Grounds", "حقائق اور قانونی بنیادیں")
    p.x_clauses("1", _paras(v("Notice Details")))

    p.x_section(2, "Demands", "مطالبات")
    p.x_clause("2.1", T(
        "You are hereby called upon to comply with the demands, and to remedy the matters, "
        "set out in this notice.",
        "آپ سے مطالبہ کیا جاتا ہے کہ اس نوٹس میں بیان کردہ مطالبات پورے کریں اور مذکورہ "
        "معاملات کا ازالہ کریں۔"))
    p.x_clause("2.2", T(
        "Compliance must be completed in full and confirmed to the sender in writing.",
        "تعمیل مکمل طور پر کی جائے اور اس کی تحریری اطلاع نوٹس بھیجنے والے کو دی جائے۔"))

    p.x_section(3, "Response Deadline", "جواب کی مدت")
    p.x_clause("3.1", T(
        f"You are required to respond and comply within {days} from the date of receipt "
        "of this notice.",
        f"آپ اس نوٹس کی وصولی کی تاریخ سے {days} کے اندر جواب دینے اور تعمیل کرنے کے پابند ہیں۔"))

    p.x_section(4, "Consequences of Non-Compliance", "عدم تعمیل کے نتائج")
    p.x_clause("4.1", T(
        "Failing compliance within the stated period, the sender shall be at liberty to "
        "initiate appropriate civil and/or criminal proceedings before the competent court "
        "or forum, entirely at your risk as to costs and consequences.",
        "مقررہ مدت میں تعمیل نہ کرنے کی صورت میں نوٹس بھیجنے والا مجاز عدالت یا فورم میں مناسب "
        "دیوانی اور/یا فوجداری کارروائی شروع کرنے کا حق رکھتا ہے، جس کے تمام اخراجات اور "
        "نتائج کی ذمہ داری آپ پر ہوگی۔"))
    p.x_clause("4.2", T(
        "This notice is issued without prejudice to all other rights and remedies available "
        "to the sender under law.",
        "یہ نوٹس نوٹس بھیجنے والے کے دیگر تمام قانونی حقوق اور چارہ جوئی کو متاثر کیے بغیر "
        "جاری کیا جاتا ہے۔"))

    p.x_section(5, "Signature and Dispatch Details", "دستخط اور ترسیل کی تفصیلات", keep=60)
    p.x_sign_row([(T("Signature of Sender", "دستخط (نوٹس بھیجنے والا)"),
                   v("Sender Name"), "")], space=20)
    p.x_sign_row([(T("Date", "تاریخ"), "", v("Notice Date")),
                  (T("Place", "مقام"), "", "")], space=0)
    p.x_sign_row([
        (T("Mode of dispatch (registered post / courier / email)",
           "ارسال کا طریقہ (رجسٹرڈ ڈاک / کوریئر / ای میل)"), "", ""),
        (T("Receipt / tracking no.", "رسید / ٹریکنگ نمبر"), "", ""),
        (T("Date of dispatch", "ارسال کی تاریخ"), "", ""),
    ], space=14)


def _tpl_affidavit(p, v, ref, today):
    u = p.lx_urdu
    T = (lambda en, ur: ur if u else en)
    father = v("Father's Name")

    p.x_title(T("Affidavit", "حلف نامہ"),
              T("Sworn statement made on oath or solemn affirmation",
                "حلفیہ بیان بصورت قسم یا پختہ اقرار"))
    p.x_meta([(T("Reference No.", "حوالہ نمبر"), ref),
              (T("Date of Affidavit", "حلف نامے کی تاریخ"), v("Date"))])
    p.x_cards([
        (T("Deponent", "حلف کنندہ"),
         [(T("Full name", "نام"), v("Applicant Name")),
          (T("Father's name", "ولدیت"), v("Father's Name"))]),
        (T("Identification & Residence", "شناخت اور رہائش"),
         [(T("CNIC number", "شناختی کارڈ نمبر"), v("CNIC Number")),
          (T("Address", "پتہ"), v("Address"))]),
    ])
    p.x_para(T(
        f"I, {v('Applicant Name')}, son/daughter of {father}, "
        f"holder of CNIC No. {v('CNIC Number')}, resident of {v('Address')}, do hereby "
        "solemnly affirm and declare on oath as under:",
        f"میں، {v('Applicant Name')}، ولد/بنتِ {father}، "
        f"شناختی کارڈ نمبر {v('CNIC Number')}، ساکن {v('Address')}، حلفاً بیان کرتا/کرتی ہوں کہ:"))

    p.x_section(1, "Declarations", "بیانِ حلفی")
    p.x_clauses("", _paras(v("Statement")))

    p.x_section(2, "Verification", "تصدیق", keep=60)
    p.x_para(T(
        "I, the above-named deponent, do hereby verify on oath that the contents of the above "
        "affidavit are true and correct to the best of my knowledge and belief, and that "
        "nothing has been concealed therein.",
        "میں تصدیق کرتا/کرتی ہوں کہ مندرجہ بالا حلف نامے کے مندرجات میرے علم اور یقین کے مطابق "
        "درست اور صحیح ہیں اور ان میں کوئی امر پوشیدہ نہیں رکھا گیا۔"))
    p.x_sign_row([(T("Date", "تاریخ"), "", v("Date")),
                  (T("Place of verification", "مقامِ تصدیق"), "", "")], space=0)

    p.x_section(3, "Signature and Thumb Impression",
                "حلف کنندہ کے دستخط اور انگوٹھے کا نشان", keep=62)
    p.x_thumb_and_sign(T("Thumb impression", "انگوٹھے کا نشان"),
                       T("Signature of Deponent", "دستخط حلف کنندہ"),
                       v("Applicant Signature"))

    p.x_section(4, "Attestation - Oath Commissioner", "توثیق - اوتھ کمشنر", keep=80)
    p.x_para(T(
        "Solemnly affirmed and signed before me by the above-named deponent, who has been "
        "identified by his/her Computerised National Identity Card (CNIC).",
        "مذکورہ حلف کنندہ نے میرے روبرو حلف اٹھایا اور دستخط کیے؛ اس کی شناخت قومی شناختی "
        "کارڈ کے ذریعے کی گئی۔"))
    p.x_sign_row([(T("Name of Oath Commissioner / Notary Public",
                     "نام (اوتھ کمشنر / نوٹری پبلک)"), "", ""),
                  (T("Registration / seal no.", "رجسٹریشن / مہر نمبر"), "", "")], space=16)
    p.x_sign_row([(T("Date and place", "تاریخ اور مقام"), "", ""),
                  (T("Signature and official seal", "دستخط اور سرکاری مہر"), "", "")], space=16)


def _tpl_rent(p, v, ref, today, ns_values):
    u = p.lx_urdu
    T = (lambda en, ur: ur if u else en)
    start = v("Start Date")
    rent = v("Monthly Rent")
    deposit = v("Security Deposit")
    pay = v("Payment Date")
    maint = v("Maintenance")
    term = v("Termination Conditions")

    p.x_title(T("Rent Agreement", "کرایہ نامہ"),
              T("Residential / commercial tenancy agreement between landlord and tenant",
                "مالک مکان اور کرایہ دار کے درمیان معاہدۂ کرایہ داری"))
    p.x_meta([(T("Reference No.", "حوالہ نمبر"), ref),
              (T("Agreement Date", "معاہدے کی تاریخ"), start)])
    p.x_para(T(
        f"This Rent Agreement is made at ______________ on {start}, between:",
        f"یہ کرایہ نامہ بمقام ______________ بتاریخ {start} کو طے پایا، درمیان:"))
    p.x_cards([
        (T("Landlord (First Party)", "فریقِ اول (مالک مکان)"),
         [(T("Name", "نام"), v("Landlord"))]),
        (T("Tenant (Second Party)", "فریقِ دوم (کرایہ دار)"),
         [(T("Name", "نام"), v("Tenant"))]),
    ])
    p.x_cards([
        (T("Property & Term", "جائیداد اور مدت"),
         [(T("Property", "جائیداد"), v("Property Address")),
          (T("Duration", "مدت"), v("Duration")),
          (T("Start date", "تاریخ آغاز"), start)]),
        (T("Rent & Deposit", "کرایہ اور ضمانت"),
         [(T("Monthly rent", "ماہانہ کرایہ"), rent),
          (T("Security deposit", "ضمانتی رقم"), deposit),
          (T("Payment date", "ادائیگی کی تاریخ"), pay)]),
    ])

    p.x_section(1, "Property Let", "کرایہ پر دی گئی جائیداد")
    p.x_clause("1.1", T(
        f"The Landlord lets, and the Tenant takes on rent, the following premises: "
        f"{v('Property Address')}",
        f"فریقِ اول مندرجہ ذیل جائیداد فریقِ دوم کو کرائے پر دیتا ہے اور فریقِ دوم اسے کرائے پر "
        f"لیتا ہے: {v('Property Address')}"))

    p.x_section(2, "Term of Agreement", "معاہدے کی مدت")
    p.x_clause("2.1", T(
        f"This Agreement takes effect on {start} and shall remain in force for "
        f"{v('Duration')}.",
        f"یہ معاہدہ {start} سے نافذ ہوگا اور اس کی مدت {v('Duration')} ہوگی۔"))

    p.x_section(3, "Monthly Rent", "ماہانہ کرایہ")
    if pay in ns_values:
        p.x_clause("3.1", T(
            f"The monthly rent for the premises is {rent}, payable by the Tenant to the "
            "Landlord every month on a date mutually agreed in writing.",
            f"جائیداد کا ماہانہ کرایہ {rent} مقرر ہوا، جو فریقِ دوم ہر ماہ فریقِ اول کو باہمی طور پر "
            "طے شدہ تاریخ تک ادا کرے گا۔"))
    else:
        p.x_clause("3.1", T(
            f"The monthly rent for the premises is {rent}, payable by the Tenant to the "
            f"Landlord every month. Payment date: {pay}.",
            f"جائیداد کا ماہانہ کرایہ {rent} مقرر ہوا، جو فریقِ دوم ہر ماہ فریقِ اول کو ادا کرے گا۔ "
            f"ادائیگی کی تاریخ: {pay}۔"))

    p.x_section(4, "Security Deposit", "ضمانتی رقم")
    p.x_clause("4.1", T(
        f"The Tenant has paid a security deposit of {deposit} to the Landlord, refundable at "
        "the end of the tenancy after lawful deductions for unpaid dues or damage.",
        f"فریقِ دوم نے ضمانتی رقم {deposit} فریقِ اول کو ادا کی، جو معاہدے کے اختتام پر بقایاجات "
        "یا نقصان کی قانونی کٹوتی کے بعد واپس کی جائے گی۔"))

    p.x_section(5, "Maintenance and Repairs", "مرمت اور دیکھ بھال")
    if maint in ns_values:
        p.x_clause("5.1", T(
            "Maintenance and repair responsibilities shall be as mutually agreed by the parties.",
            "مرمت اور دیکھ بھال کی ذمہ داری فریقین کی باہمی رضامندی سے طے ہوگی۔"))
    else:
        p.x_clause("5.1", T(f"Maintenance and repairs: {maint}",
                            f"مرمت اور دیکھ بھال کی ذمہ داری: {maint}"))

    p.x_section(6, "General Terms and Conditions", "عمومی شرائط و ضوابط")
    general = [
        (T("The Tenant shall use the premises only for the lawful purpose for which they are "
           "let and shall not sublet or part with possession without the Landlord's prior "
           "written consent.",
           "فریقِ دوم جائیداد کو صرف قانونی مقصد کے لیے استعمال کرے گا اور فریقِ اول کی تحریری "
           "اجازت کے بغیر اسے کسی اور کو کرائے پر یا ذیلی کرائے پر نہیں دے گا۔")),
        (T("The Tenant shall keep the premises in good condition, subject to normal wear and "
           "tear, and shall pay all electricity, gas, water and other utility bills during "
           "the tenancy.",
           "فریقِ دوم جائیداد کو اچھی حالت میں رکھے گا اور بجلی، گیس، پانی اور دیگر یوٹیلیٹی "
           "بلز بروقت ادا کرے گا۔")),
        (T("The Landlord or an authorised representative may inspect the premises at "
           "reasonable times after giving reasonable prior notice to the Tenant.",
           "فریقِ اول مناسب پیشگی اطلاع کے بعد معائنے کے لیے جائیداد میں داخل ہو سکتا ہے۔")),
        (T("Any change to this Agreement is valid only if made in writing and signed by "
           "both parties.",
           "اس معاہدے میں کوئی بھی تبدیلی صرف دونوں فریقین کی تحریری رضامندی اور دستخط سے ہوگی۔")),
        (T("This Agreement is governed by the applicable laws of Pakistan.",
           "یہ معاہدہ پاکستان کے متعلقہ قوانین کے تابع ہوگا۔")),
    ]
    p.x_clauses("6", general)

    p.x_section(7, "Termination", "معاہدے کا خاتمہ")
    term_clauses = [] if term in ns_values else _paras(term)
    term_clauses.append(T(
        "On expiry or termination, the Tenant shall hand over vacant possession of the "
        "premises to the Landlord, and the security deposit shall be refunded subject to "
        "lawful deductions.",
        "معاہدہ ختم ہونے پر فریقِ دوم جائیداد کا خالی قبضہ فریقِ اول کے حوالے کرے گا اور ضمانتی "
        "رقم قانونی کٹوتیوں کے بعد واپس کی جائے گی۔"))
    p.x_clauses("7", term_clauses)

    p.x_section(8, "Execution and Witnesses", "دستخط اور گواہان", keep=90)
    p.x_para(T(
        "IN WITNESS WHEREOF, the parties have signed this Agreement of their own free will on "
        "the date and at the place first written above.",
        "فریقین نے اس معاہدے پر مذکورہ تاریخ اور مقام پر اپنی رضامندی سے دستخط کیے۔"))
    p.x_sign_row([(T("Date", "تاریخ"), "", start),
                  (T("Place", "مقام"), "", "")], space=0)
    p.x_sign_row([(T("Landlord (First Party)", "فریقِ اول (مالک مکان)"),
                   v("Landlord Signature"), ""),
                  (T("Tenant (Second Party)", "فریقِ دوم (کرایہ دار)"),
                   v("Tenant Signature"), "")], space=22)
    p.x_sign_row([(T("Witness 1 - signature", "گواہ نمبر 1 - دستخط"), v("First Witness"), ""),
                  (T("Witness 2 - signature", "گواہ نمبر 2 - دستخط"), v("Second Witness"), "")],
                 space=20)
    p.x_sign_row([(T("Witness 1 - CNIC no.", "گواہ نمبر 1 - شناختی کارڈ نمبر"), "", ""),
                  (T("Witness 2 - CNIC no.", "گواہ نمبر 2 - شناختی کارڈ نمبر"), "", "")],
                 space=12)


PDF_REQUIRED = {
    "Rent Agreement": ["Landlord", "Tenant", "Property Address", "Monthly Rent", "Duration"],
    "Affidavit": ["Applicant Name", "Father's Name", "CNIC Number", "Address", "Statement"],
    "Legal Notice": ["Sender Name", "Sender Address", "Receiver Name", "Receiver Address",
                     "Subject", "Notice Details"],
}
PDF_CODES = {"Rent Agreement": "RNT", "Affidavit": "AFF", "Legal Notice": "NOT"}


def build_pdf(details, language, document_type):
    urdu = language == "اردو"
    if document_type not in DOC_TITLES_UR:
        raise ValueError(f"Unknown document type: {document_type}")

    data = {}
    for en_label, _ur_label, value in details:
        data[en_label] = "" if value is None else str(value).strip()

    missing = [name for name in PDF_REQUIRED[document_type] if not data.get(name)]
    if missing:
        raise ValueError("Missing required field(s): " + ", ".join(missing))

    def v(key):
        return data.get(key, "")

    today = date.today().strftime("%d-%m-%Y")
    ref = f"LX-{PDF_CODES[document_type]}-{date.today().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
    ns_values = ("Not specified", "درج نہیں")

    pdf = LexoraPDF(urdu, document_type, ref)

    # ---- cover page ----
    rows = [
        ("Reference ID", "حوالہ شناخت", ref, True),
        ("Date Generated", "تاریخِ تیاری", today, True),
        ("Language", "زبان", "اردو" if urdu else "English", False),
        ("Status", "حیثیت", "ابتدائی مسودہ" if urdu else "Preliminary Draft", False),
    ]
    if document_type == "Legal Notice":
        rows += [("Sender", "نوٹس بھیجنے والا", v("Sender Name"), False),
                 ("Recipient", "وصول کنندہ", v("Receiver Name"), False)]
    elif document_type == "Affidavit":
        rows += [("Deponent", "حلف کنندہ", v("Applicant Name"), False)]
    else:
        rows += [("Landlord", "مالک مکان", v("Landlord"), False),
                 ("Tenant", "کرایہ دار", v("Tenant"), False)]
    pdf.x_cover(document_type.upper(), rows)

    # ---- body ----
    pdf.add_page()
    if document_type == "Legal Notice":
        _tpl_notice(pdf, v, ref, today)
    elif document_type == "Affidavit":
        _tpl_affidavit(pdf, v, ref, today)
    else:
        _tpl_rent(pdf, v, ref, today, ns_values)

    if urdu:
        filename = f"LexoraAI_Urdu_{document_type.replace(' ', '_')}.pdf"
        label = "اردو PDF ڈاؤن لوڈ کریں"
    else:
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
