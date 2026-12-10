# ==============================================================================
#  © 2026 Gerard Freixa Casals i Ricard Serradell Rosell.
#  Tots els drets reservats.
#
#  Projecte: Apunts 1r Batxillerat
#  Autors: Gerard Freixa Casals i Ricard Serradell Rosell
#
#  Aquest codi font i el seu disseny estan protegits per les lleis de propietat
#  intel·lectual i drets d'autor. Queda prohibida la reproducció, còpia,
#  distribució o modificació total o parcial sense l'autorització expressa
#  dels seus autors.
# ==============================================================================

import urllib.parse
import streamlit as st
import streamlit.components.v1 as components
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
    "Anglès":       {"bandera": BANDERA_UK,  "color": "#0284c7", "classe": "tag-angles",    "icona_tema": "💬"},
    "Castellà":     {"bandera": BANDERA_ES,  "color": "#d97706", "classe": "tag-castella",  "icona_tema": "✒️"},
    "Català":       {"bandera": BANDERA_CAT, "color": "#e11d48", "classe": "tag-catala",    "icona_tema": "📖"},
    "Filosofia":    {"icona": "🧠",          "color": "#7c3aed", "classe": "tag-filosofia", "icona_tema": "🏛️"},
    "Física":       {"icona": "⚡",          "color": "#4f46e5", "classe": "tag-fisica",    "icona_tema": "🚀"},
    "Matemàtiques": {"icona": "📐",          "color": "#059669", "classe": "tag-mates",     "icona_tema": "📊"},
    "Química":      {"icona": "🧪",          "color": "#db2777", "classe": "tag-quimica",   "icona_tema": "⚗️"},
}

ASSIGNATURES_BASE = list(ESTIL_ASSIGNATURES.keys())

def icona_del_tema(tema: str, assignatura: str) -> str:
    t = tema.lower()
    regles = [
        (["socioling", "llengua", "biling", "diglòs", "diglos", "parlant", "ús social"], "🗣️"),
        (["dialect", "geograf", "parlar", "varietat", "bloc"], "🗺️"),
        (["substantiu", "nom", "adjectiu", "verb", "adverbi", "pronom", "morfolog", "sintax", "gramàt", "gramat", "oració", "oracio", "tense", "grammar"], "🔤"),
        (["ortograf", "accent", "fonèt", "fonet", "vocal", "consonant"], "🔠"),
        (["literat", "poes", "novel", "teatre", "narrat", "autor", "obra", "gènere", "genere"], "🎭"),
        (["redac", "escri", "writing", "text", "comentari", "assaig"], "✍️"),
        (["vocabul", "lèxic", "lexic", "semànt", "semant", "sinònim", "sinonim"], "💬"),
        (["cinemàt", "cinemat", "moviment", "mru", "mrua", "velocitat", "acceler", "tir"], "🚀"),
        (["dinàm", "dinam", "força", "forces", "newton", "llei", "equilibri"], "⚖️"),
        (["energia", "treball", "potència", "potencia", "calor", "termodin"], "🔋"),
        (["gravit", "òrbit", "orbit", "planeta", "univers", "kepler", "astron"], "🪐"),
        (["ona", "ones", "òptic", "optic", "llum", "so", "freqüèn", "frequen"], "🌊"),
        (["elèctr", "electr", "magnèt", "magnet", "circuit", "camp", "corrent"], "🧲"),
        (["funció", "funcio", "funcions", "límit", "limit", "derivad", "gràfic", "grafic", "continu"], "📈"),
        (["trigonom", "angle", "triangle", "sinus", "cosinus", "vector", "geometr"], "📐"),
        (["àlgebra", "algebra", "equaci", "polinomi", "matriu", "sistema", "nombre", "complex"], "🔢"),
        (["estadíst", "estadist", "probabil", "atzar", "mostra"], "🎲"),
        (["àtom", "atom", "periòd", "period", "enllaç", "estructur", "configur"], "🔬"),
        (["reacció", "reaccio", "estequiom", "mol", "dissolu", "àcid", "acid", "base", "redox"], "⚗️"),
        (["orgànic", "organic", "carboni", "hidrocarbur"], "🧬"),
        (["ètic", "etic", "moral", "polític", "politic", "justícia", "justicia", "societat"], "⚖️"),
        (["coneixement", "epistemol", "ciència", "ciencia", "veritat", "raó", "rao", "ment"], "💡"),
        (["metafís", "metafis", "realitat", "ésser", "esser", "déu", "deu", "existèn", "existen"], "🌌"),
        (["lògic", "logic", "argument", "fal·làc", "fallac", "raonament"], "🧩"),
        (["antropol", "humà", "huma", "cultura", "origen"], "🏛️"),
    ]
    for paraules_clau, emoji in regles:
        if any(p in t for p in paraules_clau):
            return emoji
    return ESTIL_ASSIGNATURES.get(assignatura, {}).get("icona_tema", "🔖")

# Estats inicials de navegació i desplaçament
if "sel_assignatura" not in st.session_state:
    st.session_state["sel_assignatura"] = "Menú principal"
if "sel_tema" not in st.session_state:
    st.session_state["sel_tema"] = "Tots"
if "input_cerca" not in st.session_state:
    st.session_state["input_cerca"] = ""
if "scroll_counter" not in st.session_state:
    st.session_state["scroll_counter"] = 0

def anar_menu_principal():
    st.session_state["sel_assignatura"] = "Menú principal"
    st.session_state["sel_tema"] = "Tots"
    st.session_state["input_cerca"] = ""
    for clau in list(st.session_state.keys()):
        if clau.startswith("oberta_"):
            st.session_state[clau] = False
    st.session_state["scroll_counter"] += 1

def al_canviar_assignatura():
    st.session_state["sel_tema"] = "Tots"
    st.session_state["input_cerca"] = ""
    if st.session_state.get("sel_assignatura") == "Menú principal":
        for clau in list(st.session_state.keys()):
            if clau.startswith("oberta_"):
                st.session_state[clau] = False
    st.session_state["scroll_counter"] += 1

def al_canviar_tema():
    st.session_state["scroll_counter"] += 1

# CSS personalitzat per donar color, relleu, banderes, tipografia i alineació a l'esquerra
st.markdown(
    f"""
    <!-- © 2026 Gerard Freixa Casals i Ricard Serradell Rosell. Tots els drets reservats. -->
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

    /* Botó de Menú principal a la barra lateral */
    [data-testid="stSidebar"] [data-testid="stButton"] button {{
        background: linear-gradient(135deg, #3730a3 0%, #0284c7 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 11px !important;
        font-weight: 700 !important;
        padding: 0.55rem 1rem !important;
        box-shadow: 0 4px 12px rgba(55, 48, 163, 0.22) !important;
        transition: all 0.18s ease !important;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {{
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(55, 48, 163, 0.32) !important;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] button p {{
        color: #ffffff !important;
        font-weight: 700 !important;
    }}

    /* Amagar contenidors d'etiquetes de color */
    [data-testid="stElementContainer"]:has(.tag-color-assig),
    .element-container:has(.tag-color-assig),
    [data-testid="stElementContainer"]:has(.tag-sub-assig),
    .element-container:has(.tag-sub-assig) {{
        display: none !important;
    }}

    /* Botons d'assignatura estil targeta i alineats a l'esquerra a la zona principal */
    [data-testid="stMain"] [data-testid="stButton"] button,
    [data-testid="stMain"] [data-testid="stBaseButton-secondary"] {{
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
    [data-testid="stMain"] [data-testid="stButton"] button:hover,
    [data-testid="stMain"] [data-testid="stBaseButton-secondary"]:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.09) !important;
        border-color: rgba(99, 102, 241, 0.45) !important;
    }}
    [data-testid="stMain"] [data-testid="stButton"] button div,
    [data-testid="stMain"] [data-testid="stBaseButton-secondary"] div,
    [data-testid="stMain"] [data-testid="stButton"] button p,
    [data-testid="stMain"] [data-testid="stBaseButton-secondary"] p {{
        justify-content: flex-start !important;
        text-align: left !important;
        font-weight: 700 !important;
        font-size: 1.03rem !important;
        display: inline-flex !important;
        align-items: center !important;
    }}

    /* Fletxa desplegable per als botons amb bandera */
    [data-testid="stElementContainer"]:has(.tag-bandera.tag-tancada) + [data-testid="stElementContainer"] button [data-testid="stMarkdownContainer"]::before,
    .element-container:has(.tag-bandera.tag-tancada) + .element-container button [data-testid="stMarkdownContainer"]::before {{
        content: "▸";
        margin-right: 0.65rem;
        font-size: 1rem;
    }}
    [data-testid="stElementContainer"]:has(.tag-bandera.tag-oberta) + [data-testid="stElementContainer"] button [data-testid="stMarkdownContainer"]::before,
    .element-container:has(.tag-bandera.tag-oberta) + .element-container button [data-testid="stMarkdownContainer"]::before {{
        content: "▾";
        margin-right: 0.65rem;
        font-size: 1rem;
    }}

    /* Banderes vectorials per a Anglès, Castellà i Català */
    [data-testid="stElementContainer"]:has(.tag-bandera) + [data-testid="stElementContainer"] button p::before,
    .element-container:has(.tag-bandera) + .element-container button p::before {{
        content: "";
        display: inline-block;
        width: 24px;
        height: 16px;
        border-radius: 3px;
        background-size: cover;
        background-position: center;
        margin-right: 0.55rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.22);
        flex-shrink: 0;
    }}
    [data-testid="stElementContainer"]:has(.tag-angles) + [data-testid="stElementContainer"] button p::before,
    .element-container:has(.tag-angles) + .element-container button p::before {{
        background-image: url("{BANDERA_UK}");
    }}
    [data-testid="stElementContainer"]:has(.tag-castella) + [data-testid="stElementContainer"] button p::before,
    .element-container:has(.tag-castella) + .element-container button p::before {{
        background-image: url("{BANDERA_ES}");
    }}
    [data-testid="stElementContainer"]:has(.tag-catala) + [data-testid="stElementContainer"] button p::before,
    .element-container:has(.tag-catala) + .element-container button p::before {{
        background-image: url("{BANDERA_CAT}");
    }}

    /* Colors específics de vora esquerra per a cada assignatura */
    [data-testid="stElementContainer"]:has(.tag-angles) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-angles) + .element-container button {{
        border-left-color: #0284c7 !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-castella) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-castella) + .element-container button {{
        border-left-color: #d97706 !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-catala) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-catala) + .element-container button {{
        border-left-color: #e11d48 !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-filosofia) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-filosofia) + .element-container button {{
        border-left-color: #7c3aed !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-fisica) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-fisica) + .element-container button {{
        border-left-color: #4f46e5 !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-mates) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-mates) + .element-container button {{
        border-left-color: #059669 !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-quimica) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-quimica) + .element-container button {{
        border-left-color: #db2777 !important;
    }}

    /* Desplegables d'apartats (Expanders) amb més color, contrast i vida */
    [data-testid="stExpander"] {{
        border-radius: 14px !important;
        border: 1px solid rgba(99, 102, 241, 0.25) !important;
        border-left: 5px solid #6366f1 !important;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05) !important;
        margin-bottom: 0.75rem !important;
        overflow: hidden;
        transition: all 0.18s ease-in-out !important;
    }}
    [data-testid="stExpander"]:hover {{
        transform: translateX(3px);
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.09) !important;
    }}
    [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(99, 102, 241, 0.09) 0%, rgba(99, 102, 241, 0.02) 100%) !important;
        font-weight: 700 !important;
        font-size: 1.02rem !important;
        padding: 0.85rem 1.15rem !important;
        transition: background 0.18s ease !important;
    }}
    [data-testid="stExpander"] summary:hover {{
        background: linear-gradient(90deg, rgba(99, 102, 241, 0.16) 0%, rgba(99, 102, 241, 0.05) 100%) !important;
    }}
    [data-testid="stExpander"] summary p {{
        font-weight: 700 !important;
        font-size: 1.01rem !important;
    }}

    /* Colors dels subapartats segons cada assignatura */
    [data-testid="stElementContainer"]:has(.tag-angles) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #0284c7 !important;
        border-color: rgba(2, 132, 199, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-angles) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(2, 132, 199, 0.11) 0%, rgba(2, 132, 199, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-castella) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #d97706 !important;
        border-color: rgba(217, 119, 6, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-castella) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(217, 119, 6, 0.11) 0%, rgba(217, 119, 6, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-catala) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #e11d48 !important;
        border-color: rgba(225, 29, 72, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-catala) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(225, 29, 72, 0.11) 0%, rgba(225, 29, 72, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-filosofia) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #7c3aed !important;
        border-color: rgba(124, 58, 237, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-filosofia) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(124, 58, 237, 0.11) 0%, rgba(124, 58, 237, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-fisica) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #4f46e5 !important;
        border-color: rgba(79, 70, 229, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-fisica) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(79, 70, 229, 0.11) 0%, rgba(79, 70, 229, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-mates) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #059669 !important;
        border-color: rgba(5, 150, 105, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-mates) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(5, 150, 105, 0.11) 0%, rgba(5, 150, 105, 0.02) 100%) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-quimica) + [data-testid="stElementContainer"] [data-testid="stExpander"] {{
        border-left-color: #db2777 !important;
        border-color: rgba(219, 39, 119, 0.28) !important;
    }}
    [data-testid="stElementContainer"]:has(.tag-quimica) + [data-testid="stElementContainer"] [data-testid="stExpander"] summary {{
        background: linear-gradient(90deg, rgba(219, 39, 119, 0.11) 0%, rgba(219, 39, 119, 0.02) 100%) !important;
    }}

    /* Píndoles d'autor i data dins dels apunts */
    .meta-apunt {{
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-bottom: 0.9rem;
    }}
    .meta-pill {{
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        background: rgba(99, 102, 241, 0.1);
        color: #4f46e5;
        border: 1px solid rgba(99, 102, 241, 0.22);
        padding: 0.2rem 0.7rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }}

    /* Estil per a les fitxes desplegables de repàs (<details>) dins els apunts */
    details {{
        background: rgba(99, 102, 241, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.22);
        border-left: 4px solid #6366f1;
        border-radius: 10px;
        padding: 0.65rem 1rem;
        margin: 0.65rem 0;
    }}
    details summary {{
        cursor: pointer;
        font-weight: 700;
        color: #4338ca;
    }}
    details[open] summary {{
        margin-bottom: 0.55rem;
        padding-bottom: 0.4rem;
        border-bottom: 1px dashed rgba(99, 102, 241, 0.25);
    }}

    /* Estil per a cites / quadres d'atenció (>) i taules Markdown */
    blockquote {{
        border-left: 4px solid #0284c7 !important;
        background: rgba(2, 132, 199, 0.06);
        padding: 0.6rem 1rem !important;
        border-radius: 0 10px 10px 0;
        margin: 0.75rem 0 !important;
    }}
    table {{
        border-collapse: collapse;
        width: 100%;
        margin: 0.8rem 0;
        border-radius: 10px;
        overflow: hidden;
    }}
    th {{
        background: rgba(79, 70, 229, 0.12);
        font-weight: 700;
        text-align: left;
    }}
    th, td {{
        padding: 0.55rem 0.8rem;
        border: 1px solid rgba(148, 163, 184, 0.25);
    }}

    /* Peu de pàgina de drets d'autor */
    .copyright-footer {{
        margin-top: 2.8rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(148, 163, 184, 0.22);
        text-align: center;
        font-size: 0.8rem;
        color: #64748b;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_resource
def iniciar_supabase():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

supabase = iniciar_supabase()

# Llegir apunts ordenats cronològicament
resposta = supabase.table("Apunts 1r batxillerat").select("*").order("created_at", desc=False).execute()
dades = resposta.data or []

# Combinar assignatures base amb qualsevol altra que hi hagi a la base de dades
assignatures_bd = {item["Assignatura"] for item in dades if item.get("Assignatura")}
assignatures = sorted(list(set(ASSIGNATURES_BASE) | assignatures_bd))
total_temes = len({(item.get("Assignatura"), item.get("Tema")) for item in dades if item.get("Tema")})

# Capçalera visual
st.markdown(
    f"""
    <div class="hero-banner">
        <h1 class="hero-title">📚 Apunts 1r Batxillerat</h1>
        <p class="hero-subtitle">Pàgina web amb els apunts de les assignatures de primer de batxillerat.</p>
        <div class="hero-footer">
            <div class="hero-stats">
                <span class="hero-stat-pill">🗂️ {len(assignatures)} Assignatures</span>
                <span class="hero-stat-pill">📑 {total_temes} Apartats</span>
            </div>
            <div class="hero-credits">
                Fet per: Gerard Freixa Casals i Ricard Serradell Rosell
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Barra lateral de navegació
st.sidebar.markdown("## 🧭 Navegació")
st.sidebar.caption("Filtra per matèria, tema o paraula clau")

# Botó directe de Menú principal (sempre redirigeix a dalt i neteja la cerca)
st.sidebar.button("Menú principal", key="btn_menu_principal", on_click=anar_menu_principal, use_container_width=True)

# NIVELL 1: Assignatura
opcions_assignatura = ["Menú principal"] + assignatures
if st.session_state["sel_assignatura"] not in opcions_assignatura:
    st.session_state["sel_assignatura"] = "Menú principal"

assignatura_elegida = st.sidebar.selectbox(
    "1. Assignatura:",
    opcions_assignatura,
    key="sel_assignatura",
    on_change=al_canviar_assignatura,
)

filtrats = dades
tema_elegit = "Tots"

# NIVELL 2: Tema (només apareix al menú lateral quan l'assignatura triada ja té apartats)
if assignatura_elegida != "Menú principal":
    filtrats = [a for a in filtrats if a.get("Assignatura") == assignatura_elegida]
    temes = sorted(list({item["Tema"] for item in filtrats if item.get("Tema")}))
    if temes:
        opcions_tema = ["Tots"] + temes
        if st.session_state["sel_tema"] not in opcions_tema:
            st.session_state["sel_tema"] = "Tots"
        tema_elegit = st.sidebar.selectbox(
            "2. Tema:",
            opcions_tema,
            key="sel_tema",
            on_change=al_canviar_tema,
        )
        if tema_elegit != "Tots":
            filtrats = [a for a in filtrats if a.get("Tema") == tema_elegit]

# Cercador de paraules clau
cerca = st.sidebar.text_input(
    "🔍 Cercar dins dels apunts:",
    placeholder="Ex: sintaxi, derivades, Kant...",
    key="input_cerca",
)
if cerca:
    c = cerca.lower()
    filtrats = [
        a for a in filtrats
        if c in a.get("Tema", "").lower() or c in a.get("Contingut", "").lower()
    ]

def mostrar_blocs_apunts(llista_apunts):
    for i, apunt in enumerate(llista_apunts):
        data = apunt.get("created_at", "")[:10]
        autor = apunt.get("Autor", "Anònim")
        st.markdown(
            f"""
            <div class="meta-apunt">
                <span class="meta-pill">✍️ {autor}</span>
                <span class="meta-pill">📅 {data}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(apunt["Contingut"], unsafe_allow_html=True)
        if i < len(llista_apunts) - 1:
            st.divider()

# VISTA 1: "Menú principal" -> Surten totes les assignatures amb color i alineades a l'esquerra
if assignatura_elegida == "Menú principal":
    st.subheader("Totes les assignatures")
    st.caption("Selecciona una assignatura per desplegar-ne els apartats:")

    if cerca:
        assignatures_visibles = sorted(list({item.get("Assignatura", "Sense assignatura") for item in filtrats}))
    else:
        assignatures_visibles = assignatures

    if not assignatures_visibles:
        st.warning("No s'ha trobat cap apunt que coincideixi amb aquesta cerca.")

    for assig in assignatures_visibles:
        estat_clau = f"oberta_{assig}"
        if estat_clau not in st.session_state:
            st.session_state[estat_clau] = False

        esta_oberta = st.session_state[estat_clau] or bool(cerca)
        simbol = "▾" if esta_oberta else "▸"

        info_estil = ESTIL_ASSIGNATURES.get(assig, {"icona": "📘", "color": "#6366f1", "classe": "tag-default"})
        apunts_assig = [a for a in filtrats if a.get("Assignatura") == assig]
        num_apartats = len({a.get("Tema") for a in apunts_assig if a.get("Tema")})

        etiqueta_comptador = f"{num_apartats} apartat{'s' if num_apartats != 1 else ''}" if num_apartats > 0 else "Buit"

        if "bandera" in info_estil:
            estat_classe = "tag-oberta" if esta_oberta else "tag-tancada"
            st.markdown(
                f'<div class="tag-color-assig tag-bandera {estat_classe} {info_estil["classe"]}"></div>',
                unsafe_allow_html=True,
            )
            etiqueta_boto = f"{assig}   ·   {etiqueta_comptador}"
        else:
            st.markdown(
                f'<div class="tag-color-assig {info_estil["classe"]}"></div>',
                unsafe_allow_html=True,
            )
            etiqueta_boto = f"{simbol}   {info_estil['icona']}  {assig}   ·   {etiqueta_comptador}"

        if st.button(etiqueta_boto, key=f"btn_{assig}", use_container_width=True):
            st.session_state[estat_clau] = not st.session_state[estat_clau]
            st.rerun()

        if esta_oberta:
            _, col_apartats = st.columns([0.03, 0.97])
            with col_apartats:
                if not apunts_assig:
                    st.info("Encara no hi ha apartats pujats en aquesta assignatura.")
                else:
                    temes_assig = sorted(list({a.get("Tema", "Sense tema") for a in apunts_assig}))
                    for tema in temes_assig:
                        apunts_tema = [a for a in apunts_assig if a.get("Tema", "Sense tema") == tema]
                        simbol_tema = icona_del_tema(tema, assig)
                        st.markdown(
                            f'<div class="tag-sub-assig {info_estil["classe"]}"></div>',
                            unsafe_allow_html=True,
                        )
                        with st.expander(f"{simbol_tema}  {tema}", expanded=bool(cerca)):
                            mostrar_blocs_apunts(apunts_tema)

# VISTA 2: Assignatura concreta al menú lateral
else:
    info_estil = ESTIL_ASSIGNATURES.get(assignatura_elegida, {"icona": "📘", "color": "#6366f1", "classe": "tag-default"})
    sufix_tema = f" — {tema_elegit}" if tema_elegit != "Tots" else ""

    if "bandera" in info_estil:
        st.markdown(
            f"""
            <h3 style="display:flex; align-items:center; gap:0.6rem; margin-bottom:0.4rem;">
                <img src="{info_estil['bandera']}" style="width:28px; height:19px; border-radius:4px; box-shadow:0 1px 3px rgba(0,0,0,0.2);" />
                <span>{assignatura_elegida}{sufix_tema}</span>
            </h3>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.subheader(f"{info_estil['icona']} {assignatura_elegida}{sufix_tema}")

    if not filtrats:
        st.info("Encara no hi ha apartats pujats en aquesta assignatura.")
    else:
        st.caption(f"Mostrant {len(filtrats)} bloc(s) d'apunts")
        temes_visibles = sorted(list({item.get("Tema", "Sense tema") for item in filtrats}))

        for tema in temes_visibles:
            apunts_del_tema = [a for a in filtrats if a.get("Tema", "Sense tema") == tema]
            simbol_tema = icona_del_tema(tema, assignatura_elegida)
            st.markdown(
                f'<div class="tag-sub-assig {info_estil["classe"]}"></div>',
                unsafe_allow_html=True,
            )
            with st.expander(f"{simbol_tema}  {tema}", expanded=(tema_elegit != "Tots" or bool(cerca))):
                mostrar_blocs_apunts(apunts_del_tema)

# Peu de pàgina de drets d'autor
st.markdown(
    '<div class="copyright-footer">© 2026 Gerard Freixa Casals i Ricard Serradell Rosell · Tots els drets reservats</div>',
    unsafe_allow_html=True,
)

# Desplaçament suau cap al principi de la pàgina quan es prem Menú principal o es canvia d'assignatura
if st.session_state["scroll_counter"] > 0:
    components.html(
        f"""
        <!-- scroll-{st.session_state["scroll_counter"]} -->
        <script>
            const parentDoc = window.parent.document;
            const mainEl = parentDoc.querySelector('[data-testid="stMain"]') || parentDoc.querySelector('section.main');
            if (mainEl) {{
                mainEl.scrollTo({{ top: 0, behavior: 'smooth' }});
            }}
            window.parent.scrollTo({{ top: 0, behavior: 'smooth' }});
        </script>
        """,
        height=0,
    )
