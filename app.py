import urllib.parse
import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Apunts 1r Batxillerat", page_icon="📚", layout="wide")

def svg_a_data_uri(svg_text: str) -> str:
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg_text.strip())

BANDERA_UK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 30">
  <rect width="60" height="30" fill="#012169"/>
  <path d="M0,0 L60,30 M60,0 L0,30" stroke="#ffffff" stroke-width="6"/>
  <path d="M0,0 L60,30 M60,0 L0,30" stroke="#C8102E" stroke-width="3.5"/>
  <path d="M30,0 v30 M0,15 h60" stroke="#ffffff" stroke-width="10"/>
  <path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/>
</svg>
""")

BANDERA_ES = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
  <rect width="60" height="40" fill="#AA151B"/>
  <rect y="10" width="60" height="20" fill="#F1BF00"/>
  <circle cx="18" cy="20" r="3.5" fill="#AA151B"/>
</svg>
""")

BANDERA_CAT = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 36">
  <rect width="60" height="36" fill="#FCDD09"/>
  <rect y="4" width="60" height="4" fill="#DA121A"/>
  <rect y="12" width="60" height="4" fill="#DA121A"/>
  <rect y="20" width="60" height="4" fill="#DA121A"/>
  <rect y="28" width="60" height="4" fill="#DA121A"/>
</svg>
""")

# Configuració visual de colors, banderes i icones per assignatura
ESTIL_ASSIGNATURES = {
    "Anglès":       {"bandera": BANDERA_UK,  "color": "#0284c7", "classe": "tag-angles"},
    "Castellà":     {"bandera": BANDERA_ES,  "color": "#d97706", "classe": "tag-castella"},
    "Català":       {"bandera": BANDERA_CAT, "color": "#e11d48", "classe": "tag-catala"},
    "Filosofia":    {"icona": "🧠",          "color": "#7c3aed", "classe": "tag-filosofia"},
    "Física":       {"icona": "⚛️",          "color": "#4f46e5", "classe": "tag-fisica"},
    "Matemàtiques": {"icona": "📐",          "color": "#059669", "classe": "tag-mates"},
    "Química":      {"icona": "🧪",          "color": "#db2777", "classe": "tag-quimica"},
}

ASSIGNATURES_BASE = list(ESTIL_ASSIGNATURES.keys())

# CSS personalitzat per donar color, relleu, banderes, tipografia i alineació a l'esquerra
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    /* Capçalera principal amb degradat */
    .hero-banner {{
        background: linear-gradient(135deg, #1e1b4b 0%, #3730a3 52%, #0284c7 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: #ffffff;
        margin-bottom: 1.6rem;
        box-shadow: 0 10px 28px rgba(30, 27, 75, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }}
    .hero-title {{
        font-size: 2.15rem;
        font-weight: 800;
        margin: 0 0 0.4rem 0;
        line-height: 1.2;
        color: #ffffff !important;
    }}
    .hero-subtitle {{
        font-size: 1.02rem;
        color: rgba(255, 255, 255, 0.9);
        margin: 0 0 1.25rem 0;
    }}
    .hero-footer {{
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        flex-wrap: wrap;
        gap: 0.85rem;
    }}
    .hero-stats {{
        display: flex;
        flex-wrap: wrap;
        gap: 0.65rem;
    }}
    .hero-stat-pill {{
        background: rgba(15, 23, 42, 0.32);
        border: 1px solid rgba(255, 255, 255, 0.18);
        padding: 0.35rem 0.85rem;
        border-radius: 10px;
        font-size: 0.85rem;
        font-weight: 600;
        color: #f8fafc;
    }}
    .hero-credits {{
        margin-left: auto;
        text-align: right;
        background: rgba(255, 255, 255, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.24);
        padding: 0.4rem 0.95rem;
        border-radius: 10px;
        font-size: 0.84rem;
        font-weight: 600;
        color: #ffffff;
    }}

    /* Amagar contenidors d'etiquetes de color */
    [data-testid="stElementContainer"]:has(.tag-color-assig),
    .element-container:has(.tag-color-assig) {{
        display: none !important;
    }}

    /* Botons d'assignatura estil targeta i alineats a l'esquerra */
    [data-testid="stButton"] button,
    [data-testid="stBaseButton-secondary"] {{
        justify-content: flex-start !important;
        text-align: left !important;
        padding: 0.95rem 1.25rem !important;
        border-radius: 14px !important;
        border: 1px solid rgba(148, 163, 184, 0.28) !important;
        border-left: 6px solid #6366f1 !important;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04) !important;
        transition: all 0.18s ease-in-out !important;
        min-height: 3.3rem !important;
    }}
    [data-testid="stButton"] button:hover,
    [data-testid="stBaseButton-secondary"]:hover {{
        transform: translateY(-2px);
