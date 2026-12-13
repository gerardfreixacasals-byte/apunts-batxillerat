import re
import unicodedata
import streamlit as st
import streamlit.components.v1 as components
from supabase import create_client

try:
    from google import genai
    from google.genai import types

    GENAI_DISPONIBLE = True
except ImportError:
    GENAI_DISPONIBLE = False

# ==============================================================================
# 1. CONFIGURACIÓ DE PÀGINA I CONNEXIÓ SUPABASE
# ==============================================================================
st.set_page_config(
    page_title="Apunts 1r Batxillerat",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

SUPABASE_URL = "https://tumosnbwlrvavrvxralw.supabase.co"
SUPABASE_KEY = "sb_publishable_j-InO2PdBoxV2zDW_EyW-g_cUWwc-S7"
TAULA = "Apunts 1r batxillerat"


@st.cache_resource
def get_supabase():
    return create_client(SUPABASE_URL.strip(), SUPABASE_KEY.strip())


supabase = get_supabase()

ASSIGNATURES_BASE = [
    "Anglès",
    "Castellà",
    "Català",
    "Filosofia",
    "Física",
    "Matemàtiques",
    "Química",
]

ESTILS_ASSIGNATURES = {
    "Anglès": {
        "color": "#7C3AED",  # Lila
        "btn_text": "#FFFFFF",
        "svg": """<svg width="24" height="16" viewBox="0 0 60 40" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="60" height="40" fill="#012169"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#FFF" stroke-width="8"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#C8102E" stroke-width="4"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#FFF" stroke-width="13"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#C8102E" stroke-width="8"/>
        </svg>""",
    },
    "Castellà": {
        "color": "#EA580C",  # Taronja
        "btn_text": "#FFFFFF",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="24" height="16" fill="#AA151B"/>
            <rect y="4" width="24" height="8" fill="#F1BF00"/>
        </svg>""",
    },
    "Català": {
        "color": "#DC2626",  # Vermell
        "btn_text": "#FFFFFF",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="24" height="16" fill="#FCDD09"/>
            <rect y="1.78" width="24" height="1.78" fill="#DA121A"/>
            <rect y="5.33" width="24" height="1.78" fill="#DA121A"/>
            <rect y="8.89" width="24" height="1.78" fill="#DA121A"/>
            <rect y="12.44" width="24" height="1.78" fill="#DA121A"/>
        </svg>""",
    },
    "Filosofia": {
        "color": "#94A3B8",  # Gris clar
        "btn_text": "#0F172A",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M12 2a7 7 0 0 1 4 12.7V17H8v-2.3A7 7 0 0 1 12 2z"/>
            <path d="M9 21h6"/>
        </svg>""",
    },
    "Física": {
        "color": "#CA8A04",  # Groc
        "btn_text": "#FFFFFF",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CA8A04" stroke-width="2" style="vertical-align:middle;">
            <circle cx="12" cy="12" r="2.2" fill="#CA8A04"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(-30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(90 12 12)"/>
        </svg>""",
    },
    "Matemàtiques": {
        "color": "#16A34A",  # Verd
        "btn_text": "#FFFFFF",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#16A34A" stroke-width="2.2" stroke-linecap="round" style="vertical-align:middle;">
            <path d="M4 7h16M9 7v11c0 1-1 2-2 2M15 7v9c0 2 1 3 3 3"/>
        </svg>""",
    },
    "Química": {
        "color": "#2563EB",  # Blau
        "btn_text": "#FFFFFF",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M9 3h6M10 3v5l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/>
            <path d="M7.5 14h9"/>
        </svg>""",
    },
}

DEFAULT_ESTIL = {
    "color": "#475569",
    "btn_text": "#FFFFFF",
    "svg": """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#475569" stroke-width="2" style="vertical-align:middle;">
        <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>
        <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
    </svg>""",
}


def get_estil(assignatura: str) -> dict:
    return ESTILS_ASSIGNATURES.get(assignatura, DEFAULT_ESTIL)


def get_secret(clau: str, defecte: str = "") -> str:
    try:
        return str(st.secrets.get(clau, defecte))
    except Exception:
        return defecte


# ==============================================================================
# 2. SISTEMA DE DISSENY SAAS (TIPOGRAFIES, PANELL STICKY IA I @media print)
# ==============================================================================
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    h1, h2, h3, h4, .brand-title, .topic-main-title {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        letter-spacing: -0.02em;
    }
    code, pre {
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Amagar elements genèrics de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none !important;}
    [data-testid="stDecoration"] {display: none !important;}
    [data-testid="stStatusWidget"] {visibility: hidden;}

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 3rem;
        max-width: 1340px;
    }

    /* Panell fix (sticky) a la dreta per al Tutor IA */
    div[data-testid="stColumn"]:has(.tutor-sticky-anchor) {
        position: sticky !important;
        top: 1.25rem !important;
        align-self: flex-start !important;
        height: fit-content !important;
        z-index: 10;
    }
    .tutor-header {
        border-radius: 12px;
        padding: 0.75rem 0.95rem;
        margin-bottom: 0.55rem;
        background: var(--secondary-background-color);
        border: 1px solid rgba(148, 163, 184, 0.28);
    }

    /* Capçalera superior de marca */
    .top-brand-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.65rem 1.1rem;
        margin-bottom: 1.1rem;
        border-radius: 14px;
        border: 1px solid rgba(148, 163, 184, 0.25);
        background: var(--secondary-background-color);
    }
    .brand-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.76rem;
        font-weight: 600;
        padding: 0.22rem 0.65rem;
        border-radius: 999px;
        background: rgba(37, 99, 235, 0.12);
        color: #2563EB;
        border: 1px solid rgba(37, 99, 235, 0.28);
    }

    /* Ruta de navegació (Breadcrumb) */
    .breadcrumb-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.42rem 0.85rem;
        border-radius: 10px;
        font-size: 0.86rem;
        font-weight: 600;
        background: var(--secondary-background-color);
        border: 1px solid rgba(148, 163, 184, 0.26);
        min-height: 40px;
    }

    /* Targetes de la pantalla d'inici */
    .subject-card {
        border: 1px solid rgba(148, 163, 184, 0.26);
        border-radius: 14px;
        padding: 1.15rem 1.25rem;
        margin-bottom: 0.5rem;
        background: var(--secondary-background-color);
        transition: transform 0.18s cubic-bezier(.2,.8,.2,1), box-shadow 0.18s ease;
    }
    .subject-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.09);
    }

    /* Capçalera de tema i índex interactiu */
    .topic-header-card {
        border-radius: 14px;
        padding: 1.25rem 1.5rem;
        margin-top: 0.35rem;
        margin-bottom: 1.1rem;
        border: 1px solid rgba(148, 163, 184, 0.25);
        background: var(--secondary-background-color);
    }
    .toc-box {
        border-radius: 14px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.4rem;
        background: var(--secondary-background-color);
        box-shadow: 0 2px 12px rgba(15, 23, 42, 0.04);
    }
    .toc-title {
        font-size: 0.8rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 0.7rem;
    }
    .toc-links {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
    }
    .toc-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.44rem 0.9rem;
        border-radius: 9px;
        font-size: 0.89rem;
        font-weight: 600;
        text-decoration: none !important;
        transition: all 0.16s ease;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
    }

    /* Blocs de cita estil definició/nota */
    blockquote {
        border-left: 4px solid #2563EB !important;
        background: rgba(37, 99, 235, 0.06);
        padding: 0.75rem 1rem !important;
        border-radius: 0 10px 10px 0;
        margin: 0.9rem 0 !important;
    }

    /* Taules i desplegables d'autoavaluació */
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 1rem 0;
        font-size: 0.94rem;
        border-radius: 10px;
        overflow: hidden;
    }
    th {
        background-color: rgba(148, 163, 184, 0.14);
        font-weight: 700;
    }
    th, td {
        padding: 0.6rem 0.8rem;
        border: 1px solid rgba(148, 163, 184, 0.26);
    }
    details {
        border: 1px solid rgba(148, 163, 184, 0.32);
        border-radius: 12px;
        padding: 0.85rem 1.1rem;
        margin-top: 1.2rem;
        background: var(--secondary-background-color);
    }
    summary {
        cursor: pointer;
        font-weight: 700;
    }

    /* Resultats de cerca */
    .search-hit {
        border-left: 4px solid #2563EB;
        padding: 0.8rem 1.05rem;
        margin-bottom: 0.65rem;
        border-radius: 0 12px 12px 0;
        background: var(--secondary-background-color);
        border-top: 1px solid rgba(148, 163, 184, 0.2);
        border-right: 1px solid rgba(148, 163, 184, 0.2);
        border-bottom: 1px solid rgba(148, 163, 184, 0.2);
    }

    /* Peu de pàgina formal */
    .footer-copyright {
        margin-top: 2.8rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(148, 163, 184, 0.25);
        text-align: center;
        font-size: 0.84rem;
        opacity: 0.75;
    }

    /* =========================================================================
       MODE D'IMPRESSIÓ / EXPORTACIÓ PDF NETA (Ctrl+P / Cmd+P)
       ========================================================================= */
    @media print {
        [data-testid="stSidebar"],
        header[data-testid="stHeader"],
        div[data-testid="stColumn"]:has(.tutor-sticky-anchor),
        .top-brand-bar,
        .breadcrumb-pill,
        .stButton,
        .stSelectbox,
        .stTextInput,
        .stRadio,
        .stExpander,
        .toc-box {
            display: none !important;
        }
        .block-container {
            max-width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
        }
        .topic-header-card {
            border: none !important;
            border-bottom: 2px solid #334155 !important;
            border-radius: 0 !important;
            padding: 0 0 0.6rem 0 !important;
        }
        details {
            border: 1px solid #cbd5e1 !important;
            page-break-inside: avoid;
        }
        details > summary {
            margin-bottom: 0.5rem;
        }
        details > *:not(summary) {
            display: block !important;
        }
    }
</style>
""",
    unsafe_allow_html=True,
)


# ==============================================================================
# 3. GESTIÓ DE DADES, EXTRACCIÓ DE FÓRMULES I UTILITATS
# ==============================================================================
def normalitzar_text(txt: str) -> str:
    txt = unicodedata.normalize("NFD", txt or "")
    txt = "".join(c for c in txt if unicodedata.category(c) != "Mn")
    return txt.lower()


def ordenar_tema_clau(registre: dict):
    tema = registre.get("Tema", "")
    m = re.match(r"^\s*(\d+)", tema)
    num = int(m.group(1)) if m else 9999
    return (num, tema.lower())


@st.cache_data(ttl=25)
def carregar_apunts():
    res = supabase.table(TAULA).select("*").execute()
    dades = res.data or []
    return sorted(dades, key=ordenar_tema_clau)


def preparar_contingut_amb_index(contingut: str):
    """Detecta els subtítols ### i hi injecta àncores HTML per a l'índex intern."""
    linies = contingut.splitlines()
    seccions = []
    sortida = []
    for linia in linies:
        m = re.match(r"^###\s+(.+)$", linia.strip())
        if m:
            titol_net = re.sub(r"\*+", "", m.group(1)).strip()
            ancora = f"sec-{len(seccions)}"
            seccions.append((titol_net, ancora))
            sortida.append(f'<div id="{ancora}" style="scroll-margin-top: 75px;"></div>\n')
        sortida.append(linia)
    return "\n".join(sortida), seccions


def mostrar_visualitzador_en_tema(assignatura: str, tema: str, idx_actual: int) -> bool:
    t_norm = normalitzar_text(tema)
    if assignatura == "Física":
        m = re.match(r"^\s*(\d+)", tema)
        num_tema = int(m.group(1)) if m else (idx_actual + 1)
        return num_tema in (2, 3) or idx_actual in (1, 2)
    if assignatura == "Matemàtiques":
        return "vector" in t_norm or "geometria" in t_norm
    return False


def extreure_formules_tema(contingut: str) -> list[str]:
    """Extreu fórmules en bloc $$...$$ d'un tema."""
    blocs = re.findall(r"\$\$(.+?)\$\$", contingut, flags=re.DOTALL)
    return [f"$$\n{b.strip()}\n$$" for b in blocs if b.strip()]


# ==============================================================================
# 4. TUTOR IA CONTEXTUAL (GEMINI API + 3 MIDES AMPLIABLES)
# ==============================================================================
def consultar_tutor_ia(assignatura: str, tema: str, contingut: str, historial: list[dict]) -> str:
    api_key = get_secret("GEMINI_API_KEY", "").strip()
    if not GENAI_DISPONIBLE:
        return "⚠️ Falta instal·lar `google-genai` al fitxer `requirements.txt` de GitHub."
    if not api_key:
        return "⚠️ Falta configurar `GEMINI_API_KEY` als **Secrets** de Streamlit Cloud."

    instruccio_sistema = (
        f"Ets un tutor expert de 1r de Batxillerat per a l'assignatura de {assignatura}. "
        f"L'alumne està estudiant ara mateix el tema: «{tema}».\n\n"
        "Regles:\n"
        "- Basa les teves respostes prioritàriament en els apunts del tema que tens a continuació.\n"
        "- Respon en l'idioma en què et pregunti l'alumne (per defecte en català, o en castellà/anglès si correspon a l'assignatura).\n"
        "- Sigues clar, directe, pedagògic i rigorós. Fes servir Markdown i LaTeX ($...$ / $$...$$) per a fórmules.\n"
        "- Si et demanen un exercici, planteja'l amb rigor i ofereix la solució explicada pas a pas.\n\n"
        f"--- APUNTS DEL TEMA ACTUAL ---\n{contingut[:18000]}"
    )

    client = genai.Client(api_key=api_key)
    missatges_api = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["text"])],
        )
        for m in historial[-10:]
    ]

    ultim_error = ""
    for model_id in ("gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.5-flash-lite"):
        try:
            resp = client.models.generate_content(
                model=model_id,
                contents=missatges_api,
                config=types.GenerateContentConfig(
                    system_instruction=instruccio_sistema,
                    temperature=0.4,
                ),
            )
            if resp and resp.text:
                return resp.text.strip()
        except Exception as e:
            ultim_error = str(e)
            continue

    return f"⚠️ No s'ha pogut obtenir resposta de la IA en aquest moment ({ultim_error[:140]})."


def render_panell_tutor_ia(apunt: dict, assignatura: str, estil: dict, mida: str = "normal"):
    tema_id = apunt["id"]
    if "xat_historial" not in st.session_state:
        st.session_state["xat_historial"] = {}
    if tema_id not in st.session_state["xat_historial"]:
        st.session_state["xat_historial"][tema_id] = []

    historial = st.session_state["xat_historial"][tema_id]

    # Àncora CSS perquè el panell lateral sigui sticky (només quan no és pantalla completa)
    if mida != "pantalla_completa":
        st.markdown('<div class="tutor-sticky-anchor"></div>', unsafe_allow_html=True)

    # Capçalera del panell
    etiqueta_mida = {
        "normal": "Compacte",
        "ampliat": "Vista dividida",
        "pantalla_completa": "Pantalla completa",
    }.get(mida, "Compacte")

    st.markdown(
        f"""
        <div class="tutor-header" style="border-top: 4px solid {estil['color']};">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;">
                <span style="font-weight:800;font-size:1rem;">🤖 Tutor IA del tema</span>
                <span style="font-size:0.72rem;font-weight:700;padding:2px 8px;border-radius:999px;background:{estil['color']}22;color:{estil['color']};">
                    {assignatura} · {etiqueta_mida}
                </span>
            </div>
            <div style="font-size:0.8rem;opacity:0.78;margin-top:0.2rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                {apunt['Tema']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Controls de mida del panell (Ampliar / Reduir / Pantalla completa)
    if mida == "normal":
        s1, s2 = st.columns(2)
        if s1.button("◫ Ampliar (50/50)", key=f"sz_amp_{tema_id}", use_container_width=True):
            st.session_state["mida_tutor"] = "ampliat"
            st.rerun()
        if s2.button("⛶ Pantalla completa", key=f"sz_full_{tema_id}", use_container_width=True):
            st.session_state["mida_tutor"] = "pantalla_completa"
            st.rerun()
    elif mida == "ampliat":
        s1, s2 = st.columns(2)
        if s1.button("⤡ Reduir", key=f"sz_norm_{tema_id}", use_container_width=True):
            st.session_state["mida_tutor"] = "normal"
            st.rerun()
        if s2.button("⛶ Pantalla completa", key=f"sz_full_{tema_id}", use_container_width=True):
            st.session_state["mida_tutor"] = "pantalla_completa"
            st.rerun()
    else:
        s1, s2 = st.columns(2)
        if s1.button("← Tornar als apunts", key=f"sz_back_{tema_id}", type="primary", use_container_width=True):
            st.session_state["mida_tutor"] = "normal"
            st.rerun()
        if s2.button("◫ Vista dividida (50/50)", key=f"sz_split_{tema_id}", use_container_width=True):
            st.session_state["mida_tutor"] = "ampliat"
            st.rerun()

    api_configurada = GENAI_DISPONIBLE and bool(get_secret("GEMINI_API_KEY", "").strip())

    # Botons d'acció ràpida
    q1, q2, q3 = st.columns([2, 2, 0.9])
    pregunta_rapida = None
    if q1.button("📝 Resum", key=f"q_resum_{tema_id}", use_container_width=True, disabled=not api_configurada):
        pregunta_rapida = "Fes-me un resum esquema amb els 5 punts més importants d'aquest tema per repassar abans de l'examen."
    if q2.button("✏️ Exercici", key=f"q_ex_{tema_id}", use_container_width=True, disabled=not api_configurada):
        pregunta_rapida = "Posa'm un exercici pràctic d'aquest tema de nivell de 1r de Batxillerat i resol-lo pas a pas."
    if q3.button("🗑️", key=f"q_clr_{tema_id}", use_container_width=True, help="Netejar conversa"):
        st.session_state["xat_historial"][tema_id] = []
        st.rerun()

    # Alçada adaptada a la mida del xat
    alcada_xat = {"normal": 400, "ampliat": 540, "pantalla_completa": 560}.get(mida, 400)

    # Contenidor amb scroll intern per als missatges
    with st.container(height=alcada_xat, border=True):
        if not api_configurada:
            st.info(
                "Per activar el Tutor IA:\n"
                "1. Afegeix `google-genai` a `requirements.txt`.\n"
                "2. Desa `GEMINI_API_KEY` als **Secrets** de Streamlit Cloud."
            )
        elif not historial:
            st.caption(
                "Pregunta qualsevol dubte sobre aquest apartat: explicacions més senzilles, exemples resolts o definicions."
            )
        else:
            for msg in historial:
                avatar = "🧑‍🎓" if msg["role"] == "user" else "🤖"
                with st.chat_message("user" if msg["role"] == "user" else "assistant", avatar=avatar):
                    st.markdown(msg["text"])

    # Entrada de missatges (st.chat_input en pantalla completa; formulari integrat en lateral)
    nova_pregunta = pregunta_rapida
    if mida == "pantalla_completa":
        prompt_full = st.chat_input(
            f"Pregunta qualsevol dubte sobre «{apunt['Tema']}»...",
            disabled=not api_configurada,
        )
        if prompt_full and prompt_full.strip():
            nova_pregunta = prompt_full.strip()
    else:
        with st.form(key=f"form_tutor_{tema_id}", clear_on_submit=True):
            c_in, c_send = st.columns([4, 1.35])
            pregunta_usuari = c_in.text_input(
                "Dubte",
                placeholder="Escriu el teu dubte...",
                label_visibility="collapsed",
                disabled=not api_configurada,
            )
            enviat = c_send.form_submit_button("Enviar", use_container_width=True, disabled=not api_configurada)
            if enviat and pregunta_usuari.strip():
                nova_pregunta = pregunta_usuari.strip()

    if nova_pregunta:
        historial.append({"role": "user", "text": nova_pregunta})
        with st.spinner("Pensant resposta..."):
            resposta = consultar_tutor_ia(assignatura, apunt["Tema"], apunt.get("Contingut", ""), historial)
        historial.append({"role": "model", "text": resposta})
        st.rerun()


# ==============================================================================
# 5. LABORATORIS INTERACTIUS A 60 FPS (HTML5 CANVAS + JAVASCRIPT)
# ==============================================================================
def render_laboratori_fisica_60fps():
    html_fisica = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
        * { box-sizing: border-box; font-family: 'Inter', -apple-system, sans-serif; }
        body { margin: 0; background: #0f172a; color: #f8fafc; padding: 14px; border-radius: 12px; }
        .tabs { display: flex; gap: 8px; margin-bottom: 12px; }
        .tab-btn {
            background: #1e293b; color: #cbd5e1; border: 1px solid #334155;
            padding: 7px 14px; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 13px;
        }
        .tab-btn.active { background: #ca8a04; color: #fff; border-color: #facc15; }
        .controls { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 10px; margin-bottom: 10px; }
        .ctrl { background: #1e293b; padding: 8px 11px; border-radius: 8px; border: 1px solid #334155; }
        .ctrl label { display: flex; justify-content: space-between; font-size: 12px; color: #94a3b8; margin-bottom: 4px; }
        .ctrl label span { color: #facc15; font-weight: 700; }
        input[type=range] { width: 100%; accent-color: #eab308; cursor: pointer; }
        .metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 10px; }
        .metric { background: #1e293b; padding: 7px 10px; border-radius: 8px; text-align: center; border: 1px solid #334155; }
        .metric .k { font-size: 11px; color: #94a3b8; }
        .metric .v { font-size: 14px; font-weight: 700; color: #facc15; margin-top: 2px; }
        canvas { width: 100%; height: 270px; background: #020617; border-radius: 10px; border: 1px solid #1e293b; display: block; }
        .toolbar { display: flex; gap: 8px; margin-top: 8px; align-items: center; }
        .action-btn {
            background: #ca8a04; color: #fff; border: none; padding: 6px 14px;
            border-radius: 7px; font-weight: 600; font-size: 12px; cursor: pointer;
        }
        .action-btn.sec { background: #334155; }
    </style>
    </head>
    <body>
        <div class="tabs">
            <button class="tab-btn active" id="btnTab1" onclick="setMode('parabolic')">Tir parabòlic i caiguda lliure</button>
            <button class="tab-btn" id="btnTab2" onclick="setMode('rectilini')">Moviment rectilini (MRU / MRUA)</button>
        </div>

        <div id="panelParabolic">
            <div class="controls">
                <div class="ctrl"><label>Velocitat inicial v₀ <span id="lblV0">22 m/s</span></label><input type="range" id="inV0" min="4" max="50" step="0.5" value="22"></div>
                <div class="ctrl"><label>Angle α <span id="lblAng">45°</span></label><input type="range" id="inAng" min="0" max="90" step="1" value="45"></div>
                <div class="ctrl"><label>Alçada inicial y₀ <span id="lblY0">0 m</span></label><input type="range" id="inY0" min="0" max="40" step="1" value="0"></div>
            </div>
            <div class="metrics">
                <div class="metric"><div class="k">Alçada màx. (y_max)</div><div class="v" id="mYmax">-</div></div>
                <div class="metric"><div class="k">Abast (x_max)</div><div class="v" id="mXmax">-</div></div>
                <div class="metric"><div class="k">Temps de vol</div><div class="v" id="mTvol">-</div></div>
                <div class="metric"><div class="k">Components (v₀x, v₀y)</div><div class="v" id="mComp">-</div></div>
            </div>
        </div>

        <div id="panelRectilini" style="display:none;">
            <div class="controls">
                <div class="ctrl"><label>Posició inicial x₀ <span id="lblX0">0 m</span></label><input type="range" id="inX0" min="-20" max="20" step="1" value="0"></div>
                <div class="ctrl"><label>Velocitat inicial v₀ <span id="lblVr0">4 m/s</span></label><input type="range" id="inVr0" min="-15" max="20" step="0.5" value="4"></div>
                <div class="ctrl"><label>Acceleració a <span id="lblAcc">2.0 m/s²</span></label><input type="range" id="inAcc" min="-5" max="8" step="0.5" value="2"></div>
            </div>
            <div class="metrics">
                <div class="metric"><div class="k">Posició t = 5 s</div><div class="v" id="mX5">-</div></div>
                <div class="metric"><div class="k">Posició t = 10 s</div><div class="v" id="mX10">-</div></div>
                <div class="metric"><div class="k">Velocitat t = 10 s</div><div class="v" id="mV10">-</div></div>
                <div class="metric"><div class="k">Tipus moviment</div><div class="v" id="mTipus">-</div></div>
            </div>
        </div>

        <canvas id="cv" width="820" height="270"></canvas>
        <div class="toolbar">
            <button class="action-btn" id="btnPlay" onclick="togglePlay()">⏸ Pausa</button>
            <button class="action-btn sec" onclick="restartAnim()">↺ Reiniciar animació</button>
            <span style="font-size:12px;color:#94a3b8;margin-left:auto;" id="timeReadout">t = 0.00 s</span>
        </div>

    <script>
        const cv = document.getElementById('cv');
        const ctx = cv.getContext('2d');
        let mode = 'parabolic';
        let playing = true;
        let animT = 0;
        let lastTs = performance.now();

        function setMode(m) {
            mode = m;
            animT = 0;
            document.getElementById('btnTab1').classList.toggle('active', m === 'parabolic');
            document.getElementById('btnTab2').classList.toggle('active', m === 'rectilini');
            document.getElementById('panelParabolic').style.display = m === 'parabolic' ? 'block' : 'none';
            document.getElementById('panelRectilini').style.display = m === 'rectilini' ? 'block' : 'none';
        }
        function togglePlay() {
            playing = !playing;
            document.getElementById('btnPlay').textContent = playing ? '⏸ Pausa' : '▶ Reproduir';
        }
        function restartAnim() { animT = 0; playing = true; document.getElementById('btnPlay').textContent = '⏸ Pausa'; }

        function drawArrow(x1, y1, x2, y2, color) {
            const ang = Math.atan2(y2 - y1, x2 - x1);
            ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 2.2;
            ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
            ctx.beginPath();
            ctx.moveTo(x2, y2);
            ctx.lineTo(x2 - 8 * Math.cos(ang - 0.4), y2 - 8 * Math.sin(ang - 0.4));
            ctx.lineTo(x2 - 8 * Math.cos(ang + 0.4), y2 - 8 * Math.sin(ang + 0.4));
            ctx.closePath(); ctx.fill();
        }

        function loop(ts) {
            const dt = Math.min(0.05, (ts - lastTs) / 1000);
            lastTs = ts;
            ctx.clearRect(0, 0, cv.width, cv.height);

            ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1;
            for (let x = 40; x < cv.width; x += 40) { ctx.beginPath(); ctx.moveTo(x, 15); ctx.lineTo(x, cv.height - 25); ctx.stroke(); }
            for (let y = 20; y < cv.height - 20; y += 35) { ctx.beginPath(); ctx.moveTo(40, y); ctx.lineTo(cv.width - 20, y); ctx.stroke(); }

            if (mode === 'parabolic') {
                const v0 = parseFloat(document.getElementById('inV0').value);
                const ang = parseFloat(document.getElementById('inAng').value);
                const y0 = parseFloat(document.getElementById('inY0').value);
                document.getElementById('lblV0').textContent = v0.toFixed(1) + ' m/s';
                document.getElementById('lblAng').textContent = ang + '°';
                document.getElementById('lblY0').textContent = y0 + ' m';

                const g = 9.81;
                const rad = ang * Math.PI / 180;
                const v0x = v0 * Math.cos(rad);
                const v0y = v0 * Math.sin(rad);
                const tVol = (v0y + Math.sqrt(v0y*v0y + 2*g*y0)) / g;
                const tPuj = v0y / g;
                const yMax = y0 + v0y*tPuj - 0.5*g*tPuj*tPuj;
                const xMax = v0x * tVol;

                document.getElementById('mYmax').textContent = yMax.toFixed(2) + ' m';
                document.getElementById('mXmax').textContent = xMax.toFixed(2) + ' m';
                document.getElementById('mTvol').textContent = tVol.toFixed(2) + ' s';
                document.getElementById('mComp').textContent = `(${v0x.toFixed(1)}, ${v0y.toFixed(1)})`;

                if (playing && tVol > 0) {
                    animT += dt;
                    if (animT > tVol) animT = 0;
                }
                document.getElementById('timeReadout').textContent = `t = ${animT.toFixed(2)} s`;

                const maxX = Math.max(xMax * 1.12, 12);
                const maxY = Math.max(yMax * 1.18, 12);
                const padL = 45, padB = 30, padT = 20, padR = 25;
                const sx = x => padL + (x / maxX) * (cv.width - padL - padR);
                const sy = y => (cv.height - padB) - (y / maxY) * (cv.height - padT - padB);

                ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.6;
                ctx.beginPath(); ctx.moveTo(padL, padT); ctx.lineTo(padL, cv.height - padB); ctx.lineTo(cv.width - padR, cv.height - padB); ctx.stroke();

                ctx.strokeStyle = 'rgba(250, 204, 21, 0.38)'; ctx.lineWidth = 2.5; ctx.setLineDash([5, 4]);
                ctx.beginPath();
                for (let i = 0; i <= 80; i++) {
                    const t = (tVol * i) / 80;
                    const px = sx(v0x * t), py = sy(Math.max(0, y0 + v0y*t - 0.5*g*t*t));
                    i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
                }
                ctx.stroke(); ctx.setLineDash([]);

                const curX = v0x * animT;
                const curY = Math.max(0, y0 + v0y * animT - 0.5 * g * animT * animT);
                const curVy = v0y - g * animT;
                const cx = sx(curX), cy = sy(curY);

                ctx.fillStyle = '#facc15';
                ctx.beginPath(); ctx.arc(cx, cy, 6.5, 0, Math.PI * 2); ctx.fill();

                drawArrow(cx, cy, cx + v0x * 1.4, cy, '#34d399');
                drawArrow(cx, cy, cx, cy - curVy * 1.4, '#f472b6');
                drawArrow(cx, cy, cx + v0x * 1.4, cy - curVy * 1.4, '#38bdf8');
            } else {
                const x0 = parseFloat(document.getElementById('inX0').value);
                const v0 = parseFloat(document.getElementById('inVr0').value);
                const a = parseFloat(document.getElementById('inAcc').value);
                document.getElementById('lblX0').textContent = x0 + ' m';
                document.getElementById('lblVr0').textContent = v0.toFixed(1) + ' m/s';
                document.getElementById('lblAcc').textContent = a.toFixed(1) + ' m/s²';

                const tMax = 10;
                const x5 = x0 + v0*5 + 0.5*a*25;
                const x10 = x0 + v0*10 + 0.5*a*100;
                const v10 = v0 + a*10;
                document.getElementById('mX5').textContent = x5.toFixed(1) + ' m';
                document.getElementById('mX10').textContent = x10.toFixed(1) + ' m';
                document.getElementById('mV10').textContent = v10.toFixed(1) + ' m/s';
                document.getElementById('mTipus').textContent = Math.abs(a) < 1e-6 ? 'MRU (a = 0)' : 'MRUA';

                if (playing) {
                    animT += dt;
                    if (animT > tMax) animT = 0;
                }
                document.getElementById('timeReadout').textContent = `t = ${animT.toFixed(2)} s / 10 s`;

                let minX = -10, maxX = 10;
                for (let i = 0; i <= 50; i++) {
                    const t = (tMax * i) / 50;
                    const val = x0 + v0*t + 0.5*a*t*t;
                    if (val < minX) minX = val;
                    if (val > maxX) maxX = val;
                }
                const padL = 45, padB = 30, padT = 20, padR = 25;
                const sx = t => padL + (t / tMax) * (cv.width - padL - padR);
                const sy = x => (cv.height - padB) - ((x - minX) / (maxX - minX)) * (cv.height - padT - padB);

                ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.4;
                ctx.beginPath(); ctx.moveTo(padL, sy(0)); ctx.lineTo(cv.width - padR, sy(0)); ctx.stroke();

                ctx.strokeStyle = '#facc15'; ctx.lineWidth = 3;
                ctx.beginPath();
                for (let i = 0; i <= 80; i++) {
                    const t = (tMax * i) / 80;
                    const px = sx(t), py = sy(x0 + v0*t + 0.5*a*t*t);
                    i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
                }
                ctx.stroke();

                const curX = x0 + v0*animT + 0.5*a*animT*animT;
                ctx.fillStyle = '#38bdf8';
                ctx.beginPath(); ctx.arc(sx(animT), sy(curX), 6.5, 0, Math.PI * 2); ctx.fill();
            }
            requestAnimationFrame(loop);
        }
        requestAnimationFrame(loop);
    </script>
    </body>
    </html>
    """
    components.html(html_fisica, height=430)


def render_laboratori_mates_60fps():
    html_mates = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
        * { box-sizing: border-box; font-family: 'Inter', -apple-system, sans-serif; }
        body { margin: 0; background: #0f172a; color: #f8fafc; padding: 14px; border-radius: 12px; }
        .tabs { display: flex; gap: 8px; margin-bottom: 12px; }
        .tab-btn {
            background: #1e293b; color: #cbd5e1; border: 1px solid #334155;
            padding: 7px 14px; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 13px;
        }
        .tab-btn.active { background: #16a34a; color: #fff; border-color: #4ade80; }
        .metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 10px; }
        .metric { background: #1e293b; padding: 7px 10px; border-radius: 8px; text-align: center; border: 1px solid #334155; }
        .metric .k { font-size: 11px; color: #94a3b8; }
        .metric .v { font-size: 13px; font-weight: 700; color: #86efac; margin-top: 2px; }
        canvas { width: 100%; height: 290px; background: #020617; border-radius: 10px; border: 1px solid #1e293b; display: block; cursor: grab; touch-action: none; }
        canvas:active { cursor: grabbing; }
        .eq-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin-top: 10px; font-size: 12px; }
        .eq-item { background: #1e293b; padding: 7px 10px; border-radius: 8px; border: 1px solid #334155; font-family: monospace; }
        .eq-item b { color: #4ade80; font-family: sans-serif; }
    </style>
    </head>
    <body>
        <div class="tabs">
            <button class="tab-btn active" id="btnM1" onclick="setMode('vectors')">Vectors al pla ℝ² (arrossega les puntes!)</button>
            <button class="tab-btn" id="btnM2" onclick="setMode('recta')">Les 6 equacions de la recta (arrossega els punts A i B)</button>
        </div>

        <div id="infoVectors">
            <div class="metrics">
                <div class="metric"><div class="k">Vector u / Vector v</div><div class="v" id="mUV">-</div></div>
                <div class="metric"><div class="k">Suma u + v</div><div class="v" id="mSuma">-</div></div>
                <div class="metric"><div class="k">Producte escalar u·v</div><div class="v" id="mDot">-</div></div>
                <div class="metric"><div class="k">Angle α</div><div class="v" id="mAng">-</div></div>
            </div>
        </div>

        <div id="infoRecta" style="display:none;">
            <div class="metrics">
                <div class="metric"><div class="k">Punt A</div><div class="v" id="mPA">-</div></div>
                <div class="metric"><div class="k">Punt B</div><div class="v" id="mPB">-</div></div>
                <div class="metric"><div class="k">Vector director u</div><div class="v" id="mDir">-</div></div>
                <div class="metric"><div class="k">Pendent (m)</div><div class="v" id="mPend">-</div></div>
            </div>
        </div>

        <canvas id="cv" width="820" height="290"></canvas>

        <div id="eqRectaBox" class="eq-grid" style="display:none;">
            <div class="eq-item"><b>1. Vectorial:</b> <span id="eq1"></span></div>
            <div class="eq-item"><b>2. Paramètriques:</b> <span id="eq2"></span></div>
            <div class="eq-item"><b>3. Contínua:</b> <span id="eq3"></span></div>
            <div class="eq-item"><b>4. General:</b> <span id="eq4"></span></div>
            <div class="eq-item"><b>5. Punt-pendent:</b> <span id="eq5"></span></div>
            <div class="eq-item"><b>6. Explícita:</b> <span id="eq6"></span></div>
        </div>

    <script>
        const cv = document.getElementById('cv');
        const ctx = cv.getContext('2d');
        const scale = 26;
        let mode = 'vectors';
        let dragging = null;

        let u = { x: 4, y: 2 };
        let v = { x: -2, y: 3 };
        let pA = { x: -3, y: -1 };
        let pB = { x: 3, y: 3 };

        function setMode(m) {
            mode = m;
            document.getElementById('btnM1').classList.toggle('active', m === 'vectors');
            document.getElementById('btnM2').classList.toggle('active', m === 'recta');
            document.getElementById('infoVectors').style.display = m === 'vectors' ? 'block' : 'none';
            document.getElementById('infoRecta').style.display = m === 'recta' ? 'block' : 'none';
            document.getElementById('eqRectaBox').style.display = m === 'recta' ? 'grid' : 'none';
            render();
        }

        function toCanvas(pt) {
            return { x: cv.width / 2 + pt.x * scale, y: cv.height / 2 - pt.y * scale };
        }
        function fromCanvas(px, py) {
            const rect = cv.getBoundingClientRect();
            const cx = (px - rect.left) * (cv.width / rect.width);
            const cy = (py - rect.top) * (cv.height / rect.height);
            return {
                x: Math.round(((cx - cv.width / 2) / scale) * 2) / 2,
                y: Math.round(((cv.height / 2 - cy) / scale) * 2) / 2
            };
        }

        cv.addEventListener('pointerdown', e => {
            const m = fromCanvas(e.clientX, e.clientY);
            if (mode === 'vectors') {
                if (Math.hypot(m.x - u.x, m.y - u.y) < 1.1) dragging = 'u';
                else if (Math.hypot(m.x - v.x, m.y - v.y) < 1.1) dragging = 'v';
            } else {
                if (Math.hypot(m.x - pA.x, m.y - pA.y) < 1.1) dragging = 'A';
                else if (Math.hypot(m.x - pB.x, m.y - pB.y) < 1.1) dragging = 'B';
            }
        });
        window.addEventListener('pointermove', e => {
            if (!dragging) return;
            const m = fromCanvas(e.clientX, e.clientY);
            m.x = Math.max(-14, Math.min(14, m.x));
            m.y = Math.max(-5, Math.min(5, m.y));
            if (dragging === 'u') u = m;
            if (dragging === 'v') v = m;
            if (dragging === 'A') pA = m;
            if (dragging === 'B') pB = m;
            render();
        });
        window.addEventListener('pointerup', () => dragging = null);

        function drawArrow(p1, p2, color, dash = []) {
            const c1 = toCanvas(p1), c2 = toCanvas(p2);
            const ang = Math.atan2(c2.y - c1.y, c2.x - c1.x);
            ctx.save();
            ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 2.6; ctx.setLineDash(dash);
            ctx.beginPath(); ctx.moveTo(c1.x, c1.y); ctx.lineTo(c2.x, c2.y); ctx.stroke();
            ctx.setLineDash([]);
            ctx.beginPath();
            ctx.moveTo(c2.x, c2.y);
            ctx.lineTo(c2.x - 10 * Math.cos(ang - 0.38), c2.y - 10 * Math.sin(ang - 0.38));
            ctx.lineTo(c2.x - 10 * Math.cos(ang + 0.38), c2.y - 10 * Math.sin(ang + 0.38));
            ctx.closePath(); ctx.fill();
            ctx.restore();
        }

        function render() {
            ctx.clearRect(0, 0, cv.width, cv.height);
            const cx = cv.width / 2, cy = cv.height / 2;

            ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1;
            for (let x = cx % scale; x < cv.width; x += scale) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, cv.height); ctx.stroke(); }
            for (let y = cy % scale; y < cv.height; y += scale) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(cv.width, y); ctx.stroke(); }

            ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.6;
            ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(cv.width, cy); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, cv.height); ctx.stroke();

            if (mode === 'vectors') {
                const s = { x: u.x + v.x, y: u.y + v.y };
                ctx.strokeStyle = 'rgba(74, 222, 128, 0.3)'; ctx.setLineDash([4, 4]);
                const cu = toCanvas(u), cvPt = toCanvas(v), cs = toCanvas(s);
                ctx.beginPath(); ctx.moveTo(cu.x, cu.y); ctx.lineTo(cs.x, cs.y); ctx.lineTo(cvPt.x, cvPt.y); ctx.stroke();
                ctx.setLineDash([]);

                drawArrow({x:0,y:0}, s, '#4ade80', [5, 3]);
                drawArrow({x:0,y:0}, u, '#38bdf8');
                drawArrow({x:0,y:0}, v, '#f472b6');

                [ {p: cu, c: '#38bdf8'}, {p: cvPt, c: '#f472b6'} ].forEach(item => {
                    ctx.fillStyle = item.c; ctx.beginPath(); ctx.arc(item.p.x, item.p.y, 7, 0, Math.PI*2); ctx.fill();
                    ctx.strokeStyle = '#fff'; ctx.lineWidth = 1.5; ctx.stroke();
                });

                const dot = u.x*v.x + u.y*v.y;
                const mu = Math.hypot(u.x, u.y), mv = Math.hypot(v.x, v.y);
                const ang = (mu > 0 && mv > 0) ? (Math.acos(Math.max(-1, Math.min(1, dot/(mu*mv)))) * 180 / Math.PI).toFixed(1) + '°' : '-';
                document.getElementById('mUV').textContent = `(${u.x}, ${u.y}) / (${v.x}, ${v.y})`;
                document.getElementById('mSuma').textContent = `(${s.x}, ${s.y})`;
                document.getElementById('mDot').textContent = dot.toFixed(2);
                document.getElementById('mAng').textContent = ang;
            } else {
                const ux = pB.x - pA.x, uy = pB.y - pA.y;
                document.getElementById('mPA').textContent = `(${pA.x}, ${pA.y})`;
                document.getElementById('mPB').textContent = `(${pB.x}, ${pB.y})`;
                document.getElementById('mDir').textContent = `(${ux}, ${uy})`;

                if (Math.abs(ux) > 1e-6) {
                    const m = uy / ux;
                    const n = pA.y - m * pA.x;
                    document.getElementById('mPend').textContent = m.toFixed(2);
                    const c1 = toCanvas({ x: -20, y: m * (-20) + n });
                    const c2 = toCanvas({ x: 20, y: m * 20 + n });
                    ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3;
                    ctx.beginPath(); ctx.moveTo(c1.x, c1.y); ctx.lineTo(c2.x, c2.y); ctx.stroke();

                    document.getElementById('eq1').textContent = `(x,y) = (${pA.x},${pA.y}) + λ(${ux},${uy})`;
                    document.getElementById('eq2').textContent = `x = ${pA.x} + ${ux}λ ; y = ${pA.y} + ${uy}λ`;
                    document.getElementById('eq3').textContent = `(x - ${pA.x})/${ux} = (y - ${pA.y})/${uy}`;
                    document.getElementById('eq4').textContent = `${uy}x - ${ux}y + ${(ux*pA.y - uy*pA.x).toFixed(1)} = 0`;
                    document.getElementById('eq5').textContent = `y - ${pA.y} = ${m.toFixed(2)}(x - ${pA.x})`;
                    document.getElementById('eq6').textContent = `y = ${m.toFixed(2)}x + ${n.toFixed(2)}`;
                } else {
                    document.getElementById('mPend').textContent = '∄ (Vertical)';
                    const c1 = toCanvas({ x: pA.x, y: -10 }), c2 = toCanvas({ x: pA.x, y: 10 });
                    ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3;
                    ctx.beginPath(); ctx.moveTo(c1.x, c1.y); ctx.lineTo(c2.x, c2.y); ctx.stroke();
                    document.getElementById('eq1').textContent = `(x,y) = (${pA.x},${pA.y}) + λ(0,${uy})`;
                    document.getElementById('eq2').textContent = `x = ${pA.x} ; y = ${pA.y} + ${uy}λ`;
                    document.getElementById('eq3').textContent = `No definida (u₁ = 0)`;
                    document.getElementById('eq4').textContent = `x - ${pA.x} = 0`;
                    document.getElementById('eq5').textContent = `No definida (∄ m)`;
                    document.getElementById('eq6').textContent = `x = ${pA.x}`;
                }

                [ {p: toCanvas(pA), l: 'A'}, {p: toCanvas(pB), l: 'B'} ].forEach(item => {
                    ctx.fillStyle = '#facc15'; ctx.beginPath(); ctx.arc(item.p.x, item.p.y, 7.5, 0, Math.PI*2); ctx.fill();
                    ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2; ctx.stroke();
                    ctx.fillStyle = '#fff'; ctx.font = 'bold 12px sans-serif'; ctx.fillText(item.l, item.p.x + 10, item.p.y - 8);
                });
            }
        }
        render();
    </script>
    </body>
    </html>
    """
    components.html(html_mates, height=465)


# ==============================================================================
# 6. ESTAT DE NAVEGACIÓ I SINCRONITZACIÓ PER URL (QUERY PARAMS)
# ==============================================================================
if "vista" not in st.session_state:
    st.session_state["vista"] = "inici"
if "assignatura_sel" not in st.session_state:
    st.session_state["assignatura_sel"] = ASSIGNATURES_BASE[0]
if "tema_id_sel" not in st.session_state:
    st.session_state["tema_id_sel"] = None
if "editor_autenticat" not in st.session_state:
    st.session_state["editor_autenticat"] = False
if "mode_zen" not in st.session_state:
    st.session_state["mode_zen"] = False
if "mostrar_tutor" not in st.session_state:
    st.session_state["mostrar_tutor"] = True
if "mida_tutor" not in st.session_state:
    st.session_state["mida_tutor"] = "normal"  # "normal", "ampliat", "pantalla_completa"

tots_apunts = carregar_apunts()

assignatures_disponibles = sorted(
    set(ASSIGNATURES_BASE) | {a["Assignatura"] for a in tots_apunts if a.get("Assignatura")}
)

if "url_inicialitzada" not in st.session_state:
    st.session_state["url_inicialitzada"] = True
    qp_assig = st.query_params.get("assignatura")
    qp_tema = st.query_params.get("tema")
    if qp_assig and qp_assig in assignatures_disponibles:
        st.session_state["assignatura_sel"] = qp_assig
        st.session_state["vista"] = "tema"
        if qp_tema and qp_tema.isdigit():
            st.session_state["tema_id_sel"] = int(qp_tema)


def obrir_tema(assignatura: str, tema_id: int | None = None):
    st.session_state["assignatura_sel"] = assignatura
    temes_assig = [a for a in tots_apunts if a["Assignatura"] == assignatura]
    if tema_id is not None:
        st.session_state["tema_id_sel"] = tema_id
    elif temes_assig:
        st.session_state["tema_id_sel"] = temes_assig[0]["id"]
    else:
        st.session_state["tema_id_sel"] = None
    st.session_state["vista"] = "tema"
    if st.session_state["mida_tutor"] == "pantalla_completa":
        st.session_state["mida_tutor"] = "normal"
    st.query_params["assignatura"] = assignatura
    if st.session_state["tema_id_sel"] is not None:
        st.query_params["tema"] = str(st.session_state["tema_id_sel"])
    elif "tema" in st.query_params:
        del st.query_params["tema"]


def anar_a_inici():
    st.session_state["vista"] = "inici"
    st.session_state["mode_zen"] = False
    st.session_state["mida_tutor"] = "normal"
    st.query_params.clear()


if st.session_state["mode_zen"]:
    st.markdown(
        """
        <style>
            [data-testid="stSidebar"], .top-brand-bar { display: none !important; }
            .block-container { max-width: 860px !important; padding-top: 1rem !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# 7. BARRA LATERAL (NAVEGACIÓ I SEGURETAT EDITOR)
# ==============================================================================
with st.sidebar:
    st.markdown("### 📘 Apunts 1r Batxillerat")
    if st.button("🏠 Pantalla d'inici", use_container_width=True):
        anar_a_inici()
        st.rerun()

    st.markdown("---")
    st.markdown("**Assignatures**")
    for assig in assignatures_disponibles:
        n_temes = sum(1 for a in tots_apunts if a["Assignatura"] == assig)
        actiu = st.session_state["vista"] in ("tema", "formulari") and st.session_state["assignatura_sel"] == assig
        label = f"{'▸ ' if actiu else ''}{assig} ({n_temes})"
        if st.button(label, key=f"nav_{assig}", use_container_width=True):
            obrir_tema(assig)
            st.rerun()

    st.markdown("---")
    with st.expander("🔐 Mode Editor", expanded=st.session_state["editor_autenticat"]):
        contrasenya_correcta = get_secret("EDITOR_PASSWORD", "gefrca2026")
        if not st.session_state["editor_autenticat"]:
            pwd = st.text_input("Contrasenya", type="password", key="pwd_input")
            if st.button("Desbloquejar edició", use_container_width=True):
                if pwd == contrasenya_correcta:
                    st.session_state["editor_autenticat"] = True
                    st.rerun()
                else:
                    st.error("Contrasenya incorrecta.")
        else:
            st.success("Mode Editor actiu")
            if st.button("➕ Crear nou apunt", use_container_width=True):
                st.session_state["vista"] = "nou"
                st.rerun()
            if st.button("🔒 Tornar a Mode Lector", use_container_width=True):
                st.session_state["editor_autenticat"] = False
                if st.session_state["vista"] in ("nou", "editar"):
                    anar_a_inici()
                st.rerun()


# ==============================================================================
# 8. CAPÇALERA DE MARCA I CERCADOR TRANSVERSAL
# ==============================================================================
if not st.session_state["mode_zen"]:
    st.markdown(
        """
        <div class="top-brand-bar">
            <div style="display:flex;align-items:center;gap:0.65rem;">
                <span style="font-size:1.25rem;">📘</span>
                <span class="brand-title" style="font-weight:800;font-size:1.05rem;">Apunts 1r de Batxillerat</span>
            </div>
            <span class="brand-badge">EDICIÓ 2026</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cerca = st.text_input(
        "🔍 Cerca transversal",
        placeholder="Cerca fórmules, conceptes o temes a totes les assignatures (ex: Ruffini, MRUA, hipèrbaton, vector)...",
        key="cerca_global",
        label_visibility="collapsed",
    )

    if cerca.strip():
        q_norm = normalitzar_text(cerca.strip())
        resultats = []
        for ap in tots_apunts:
            t_norm = normalitzar_text(ap.get("Tema", ""))
            a_norm = normalitzar_text(ap.get("Assignatura", ""))
            c_orig = ap.get("Contingut", "")
            c_norm = normalitzar_text(c_orig)

            if q_norm in t_norm or q_norm in a_norm or q_norm in c_norm:
                idx = c_norm.find(q_norm)
                if idx != -1:
                    inici = max(0, idx - 75)
                    fi = min(len(c_orig), idx + len(cerca.strip()) + 95)
                    fragment = re.sub(r"[#>*`$|]", " ", c_orig[inici:fi]).strip()
                    fragment = f"...{fragment}..."
                else:
                    fragment = "Coincidència al títol del tema o assignatura."
                resultats.append((ap, fragment))

        st.markdown(f"#### Resultats de la cerca per «{cerca.strip()}» ({len(resultats)})")
        if not resultats:
            st.info("No s'ha trobat cap coincidència als apunts.")
        else:
            for ap, frag in resultats:
                estil = get_estil(ap["Assignatura"])
                col_txt, col_btn = st.columns([5, 1])
                with col_txt:
                    st.markdown(
                        f"""
                        <div class="search-hit" style="border-left-color:{estil['color']};">
                            <div style="font-size:0.82rem;font-weight:700;color:{estil['color']};">
                                {estil['svg']} &nbsp;{ap['Assignatura']}
                            </div>
                            <div style="font-weight:700;font-size:1.02rem;margin:0.15rem 0;">{ap['Tema']}</div>
                            <div style="font-size:0.88rem;opacity:0.82;">{frag}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                with col_btn:
                    st.write("")
                    if st.button("Obrir →", key=f"srch_{ap['id']}", use_container_width=True):
                        obrir_tema(ap["Assignatura"], ap["id"])
                        st.rerun()
        st.markdown("---")


# ==============================================================================
# 9. VISTES PRINCIPALS: INICI / FORMULARI / CREAR / EDITAR / LECTURA DE TEMA
# ==============================================================================
# ------------------------------------------------------------------------------
# VISTA A: PANTALLA D'INICI
# ------------------------------------------------------------------------------
if st.session_state["vista"] == "inici":
    st.markdown("## Biblioteca d'assignatures")
    st.caption("Selecciona una matèria per consultar els esquemes, fórmules i laboratoris interactius.")

    cols = st.columns(3)
    for i, assig in enumerate(assignatures_disponibles):
        temes_a = [a for a in tots_apunts if a["Assignatura"] == assig]
        n_t = len(temes_a)
        ultim_tema = temes_a[-1]["Tema"] if temes_a else "Sense temes publicats encara"
        estil = get_estil(assig)

        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="subject-card" style="border-top: 4px solid {estil['color']};">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.55rem;">
                        <span style="font-size:1.12rem;font-weight:700;">
                            {estil['svg']} &nbsp;{assig}
                        </span>
                        <span style="font-size:0.8rem;font-weight:600;padding:2px 9px;border-radius:999px;background:{estil['color']}22;color:{estil['color']};">
                            {n_t} {'tema' if n_t == 1 else 'temes'}
                        </span>
                    </div>
                    <div style="font-size:0.85rem;opacity:0.85;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                        {ultim_tema}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(f"Obrir {assig} →", key=f"card_btn_{assig}", use_container_width=True):
                obrir_tema(assig)
                st.rerun()

# ------------------------------------------------------------------------------
# VISTA B: FULL DE FÓRMULES DE L'ASSIGNATURA (1 CLIC)
# ------------------------------------------------------------------------------
elif st.session_state["vista"] == "formulari":
    assig_actual = st.session_state["assignatura_sel"]
    estil = get_estil(assig_actual)
    temes_assig = [a for a in tots_apunts if a["Assignatura"] == assig_actual]

    c_back, c_pr = st.columns([4, 1])
    with c_back:
        if st.button("← Tornar als temes de " + assig_actual):
            obrir_tema(assig_actual, st.session_state["tema_id_sel"])
            st.rerun()
    with c_pr:
        if st.button("🖨️ Imprimir / PDF", use_container_width=True):
            components.html("<script>window.parent.print();</script>", height=0)

    st.markdown(
        f"""
        <div class="topic-header-card" style="border-left: 5px solid {estil['color']};">
            <div style="font-size:0.88rem;font-weight:700;color:{estil['color']};">
                {estil['svg']} &nbsp;{assig_actual} · Resum de consulta ràpida
            </div>
            <h2 style="margin:0.15rem 0 0 0;">📑 Full de fórmules de {assig_actual}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    hi_ha_formules = False
    for t in temes_assig:
        formules = extreure_formules_tema(t.get("Contingut", ""))
        if formules:
            hi_ha_formules = True
            st.markdown(f"### {t['Tema']}")
            cols_f = st.columns(2)
            for idx_f, form in enumerate(formules):
                with cols_f[idx_f % 2]:
                    st.markdown(form)
            st.markdown("---")

    if not hi_ha_formules:
        st.info("Aquesta assignatura no conté fórmules matemàtiques en bloc.")

# ------------------------------------------------------------------------------
# VISTA C: CREAR NOU APUNT AMB PREVISUALITZACIÓ EN VIU (MODE EDITOR)
# ------------------------------------------------------------------------------
elif st.session_state["vista"] == "nou" and st.session_state["editor_autenticat"]:
    st.markdown("## ➕ Afegir nou tema")
    col_ed, col_prev = st.columns(2)
    with col_ed:
        assig_nou = st.selectbox("Assignatura", assignatures_disponibles)
        tema_nou = st.text_input("Títol del tema (ex: 3. Dinàmica i lleis de Newton)")
        contingut_nou = st.text_area("Contingut en Markdown i LaTeX", height=420)
        b1, b2 = st.columns(2)
        if b1.button("💾 Desar apunt", use_container_width=True, type="primary"):
            if not tema_nou.strip() or not contingut_nou.strip():
                st.error("Cal omplir el títol i el contingut.")
            else:
                res = (
                    supabase.table(TAULA)
                    .insert(
                        {
                            "Assignatura": assig_nou,
                            "Tema": tema_nou.strip(),
                            "Autor": "Gerard",
                            "Contingut": contingut_nou.strip(),
                        }
                    )
                    .execute()
                )
                carregar_apunts.clear()
                nou_id = res.data[0]["id"] if res.data else None
                obrir_tema(assig_nou, nou_id)
                st.rerun()
        if b2.button("Cancel·lar", use_container_width=True):
            anar_a_inici()
            st.rerun()

    with col_prev:
        st.markdown("**Previsualització en temps real**")
        with st.container(border=True):
            st.markdown(f"### {tema_nou or 'Títol del tema'}")
            st.markdown(contingut_nou or "*Escriu a l'esquerra per veure el resultat renderitzat...*", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# VISTA D: EDITAR APUNT EXISTENT AMB PREVISUALITZACIÓ EN VIU (MODE EDITOR)
# ------------------------------------------------------------------------------
elif st.session_state["vista"] == "editar" and st.session_state["editor_autenticat"]:
    apunt_actual = next((a for a in tots_apunts if a["id"] == st.session_state["tema_id_sel"]), None)
    if not apunt_actual:
        anar_a_inici()
        st.rerun()

    st.markdown(f"## ✏️ Editant: {apunt_actual['Tema']}")
    col_ed, col_prev = st.columns(2)
    with col_ed:
        assig_ed = st.selectbox(
            "Assignatura",
            assignatures_disponibles,
            index=assignatures_disponibles.index(apunt_actual["Assignatura"]),
        )
        tema_ed = st.text_input("Títol del tema", value=apunt_actual["Tema"])
        contingut_ed = st.text_area("Contingut en Markdown i LaTeX", value=apunt_actual["Contingut"], height=440)
        b1, b2 = st.columns(2)
        if b1.button("💾 Desar canvis", use_container_width=True, type="primary"):
            supabase.table(TAULA).update(
                {
                    "Assignatura": assig_ed,
                    "Tema": tema_ed.strip(),
                    "Autor": "Gerard",
                    "Contingut": contingut_ed.strip(),
                }
            ).eq("id", apunt_actual["id"]).execute()
            carregar_apunts.clear()
            obrir_tema(assig_ed, apunt_actual["id"])
            st.rerun()
        if b2.button("Cancel·lar", use_container_width=True):
            obrir_tema(apunt_actual["Assignatura"], apunt_actual["id"])
            st.rerun()

    with col_prev:
        st.markdown("**Previsualització en temps real**")
        with st.container(border=True):
            st.markdown(f"### {tema_ed}")
            st.markdown(contingut_ed, unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# VISTA E: LECTURA D'ASSIGNATURA I TEMA (AMB TUTOR IA AMPLIABLE)
# ------------------------------------------------------------------------------
else:
    assig_actual = st.session_state["assignatura_sel"]
    estil = get_estil(assig_actual)
    temes_assig = [a for a in tots_apunts if a["Assignatura"] == assig_actual]

    if not temes_assig:
        st.markdown(f"## {estil['svg']} &nbsp;{assig_actual}", unsafe_allow_html=True)
        st.info("Encara no hi ha apunts publicats per a aquesta assignatura.")
        if st.button("← Tornar a l'inici"):
            anar_a_inici()
            st.rerun()
    else:
        ids_temes = [t["id"] for t in temes_assig]
        if st.session_state["tema_id_sel"] not in ids_temes:
            st.session_state["tema_id_sel"] = ids_temes[0]

        idx_actual = ids_temes.index(st.session_state["tema_id_sel"])
        apunt = temes_assig[idx_actual]

        # Sincronitzar URL
        st.query_params["assignatura"] = assig_actual
        st.query_params["tema"] = str(apunt["id"])

        # Estilització dinàmica amb el color de l'assignatura
        st.markdown(
            f"""
            <style>
                div[data-testid="stSelectbox"] > div > div {{
                    background-color: var(--secondary-background-color) !important;
                    border: 1.5px solid {estil['color']}55 !important;
                    border-left: 5px solid {estil['color']} !important;
                    border-radius: 12px !important;
                    font-family: 'Plus Jakarta Sans', sans-serif !important;
                    font-weight: 700 !important;
                    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05) !important;
                    transition: all 0.16s ease !important;
                }}
                div[data-testid="stSelectbox"] > div > div:hover {{
                    border-color: {estil['color']} !important;
                    box-shadow: 0 4px 14px {estil['color']}26 !important;
                }}
                button[kind="primary"] {{
                    background-color: {estil['color']} !important;
                    border-color: {estil['color']} !important;
                    color: {estil['btn_text']} !important;
                    font-weight: 700 !important;
                    border-radius: 10px !important;
                    box-shadow: 0 4px 12px {estil['color']}38 !important;
                }}
                button[kind="primary"]:hover {{
                    filter: brightness(1.06);
                    transform: translateY(-1px);
                }}
                button[kind="secondary"] {{
                    border-radius: 10px !important;
                    font-weight: 600 !important;
                }}
            </style>
            """,
            unsafe_allow_html=True,
        )

        # 1. Barra superior: Ruta de navegació + Accions ràpides (Fórmules, Tutor IA, Zen, PDF)
        es_stem = assig_actual in ("Física", "Matemàtiques", "Química")
        if es_stem:
            col_crumb, col_form, col_ia, col_zen, col_print = st.columns([2.6, 1.15, 1.15, 1.1, 0.95])
        else:
            col_crumb, col_ia, col_zen, col_print = st.columns([3.6, 1.2, 1.15, 0.95])

        with col_crumb:
            st.markdown(
                f"""
                <div class="breadcrumb-pill">
                    <span>{estil['svg']}</span>
                    <span style="color:{estil['color']};">{assig_actual}</span>
                    <span style="opacity:0.45;">/</span>
                    <span style="opacity:0.8;">Tema {idx_actual + 1} de {len(temes_assig)}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        if es_stem:
            with col_form:
                if st.button("📑 Fórmules", use_container_width=True, help="Full resum amb totes les fórmules de l'assignatura"):
                    st.session_state["vista"] = "formulari"
                    st.rerun()

        with col_ia:
            ia_label = "🤖 Amagar IA" if st.session_state["mostrar_tutor"] else "🤖 Tutor IA"
            if st.button(ia_label, use_container_width=True, disabled=st.session_state["mode_zen"]):
                st.session_state["mostrar_tutor"] = not st.session_state["mostrar_tutor"]
                if not st.session_state["mostrar_tutor"]:
                    st.session_state["mida_tutor"] = "normal"
                st.rerun()

        with col_zen:
            zen_label = "✖ Sortir Zen" if st.session_state["mode_zen"] else "🧘 Zen"
            if st.button(zen_label, use_container_width=True):
                st.session_state["mode_zen"] = not st.session_state["mode_zen"]
                if st.session_state["mode_zen"]:
                    st.session_state["mida_tutor"] = "normal"
                st.rerun()

        with col_print:
            if st.button("🖨️ PDF", use_container_width=True, help="Impressió neta per desar en PDF"):
                components.html("<script>window.parent.print();</script>", height=0)

        # 2. Selector visual de temes de l'assignatura
        if 2 <= len(temes_assig) <= 5:
            cols_temes = st.columns(len(temes_assig))
            for i_t, t_item in enumerate(temes_assig):
                es_actiu = t_item["id"] == apunt["id"]
                with cols_temes[i_t]:
                    if st.button(
                        t_item["Tema"],
                        key=f"tab_tema_{t_item['id']}",
                        type="primary" if es_actiu else "secondary",
                        use_container_width=True,
                    ):
                        if not es_actiu:
                            obrir_tema(assig_actual, t_item["id"])
                            st.rerun()
        elif len(temes_assig) > 5:
            c_prev, c_sel, c_next = st.columns([0.55, 5.5, 0.55])
            with c_prev:
                if st.button("‹", disabled=(idx_actual == 0), use_container_width=True, help="Tema anterior"):
                    obrir_tema(assig_actual, temes_assig[idx_actual - 1]["id"])
                    st.rerun()
            with c_sel:
                opcions = {t["id"]: t["Tema"] for t in temes_assig}
                nou_id = st.selectbox(
                    "Canvia de tema:",
                    options=ids_temes,
                    index=idx_actual,
                    format_func=lambda x: opcions[x],
                    label_visibility="collapsed",
                )
                if nou_id != apunt["id"]:
                    obrir_tema(assig_actual, nou_id)
                    st.rerun()
            with c_next:
                if st.button("›", disabled=(idx_actual == len(temes_assig) - 1), use_container_width=True, help="Tema següent"):
                    obrir_tema(assig_actual, temes_assig[idx_actual + 1]["id"])
                    st.rerun()

        # 3. Distribució principal segons la mida del Tutor IA
        mostrar_xat_ara = st.session_state["mostrar_tutor"] and not st.session_state["mode_zen"]
        mida_actual = st.session_state["mida_tutor"] if mostrar_xat_ara else "normal"

        if mostrar_xat_ara and mida_actual == "pantalla_completa":
            # Mode Pantalla Completa: el Tutor IA ocupa el centre de la pantalla
            _, col_centre, _ = st.columns([0.4, 4.2, 0.4])
            with col_centre:
                render_panell_tutor_ia(apunt, assig_actual, estil, mida="pantalla_completa")
        else:
            if mostrar_xat_ara:
                proporcions = [1.15, 1.15] if mida_actual == "ampliat" else [2.25, 1.05]
                col_apunt, col_xat = st.columns(proporcions, gap="large")
            else:
                col_apunt = st.container()
                col_xat = None

            with col_apunt:
                # Capçalera visual del tema
                autor_txt = apunt.get("Autor") or "Gerard"
                st.markdown(
                    f"""
                    <div class="topic-header-card" style="border-left: 5px solid {estil['color']};">
                        <div style="font-size:0.9rem;font-weight:700;color:{estil['color']};margin-bottom:0.2rem;">
                            {estil['svg']} &nbsp;{assig_actual} · Tema {idx_actual + 1} de {len(temes_assig)}
                        </div>
                        <h2 class="topic-main-title" style="margin:0.1rem 0 0.35rem 0;">{apunt['Tema']}</h2>
                        <div style="font-size:0.85rem;opacity:0.75;">✏️ {autor_txt}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # Botons d'edició (només visibles en Mode Editor)
                if st.session_state["editor_autenticat"]:
                    b1, b2, _ = st.columns([1, 1, 3])
                    if b1.button("✏️ Editar", use_container_width=True):
                        st.session_state["vista"] = "editar"
                        st.rerun()
                    if b2.button("🗑️ Eliminar", use_container_width=True):
                        supabase.table(TAULA).delete().eq("id", apunt["id"]).execute()
                        carregar_apunts.clear()
                        st.session_state["tema_id_sel"] = None
                        st.rerun()

                # Índex intern automàtic amb botons ressaltats
                contingut_render, seccions = preparar_contingut_amb_index(apunt.get("Contingut", ""))

                if len(seccions) >= 2:
                    pills_html = "".join(
                        f'<a class="toc-pill" href="#{ancora}"><span>▸</span> {titol}</a>'
                        for titol, ancora in seccions
                    )
                    st.markdown(
                        f"""
                        <style>
                            .toc-box-{apunt['id']} {{
                                border: 1.5px solid {estil['color']}55;
                                border-left: 5px solid {estil['color']};
                            }}
                            .toc-box-{apunt['id']} .toc-title {{
                                color: {estil['color']};
                            }}
                            .toc-box-{apunt['id']} .toc-pill {{
                                background: {estil['color']}14;
                                border: 1.5px solid {estil['color']}55;
                                color: {estil['color']} !important;
                            }}
                            .toc-box-{apunt['id']} .toc-pill:hover {{
                                background: {estil['color']} !important;
                                border-color: {estil['color']} !important;
                                color: {estil['btn_text']} !important;
                                transform: translateY(-1px);
                                box-shadow: 0 4px 10px {estil['color']}44;
                            }}
                        </style>
                        <div class="toc-box toc-box-{apunt['id']}">
                            <div class="toc-title">Índex interactiu del tema · Clica per anar a l'apartat</div>
                            <div class="toc-links">{pills_html}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                # Laboratori interactiu a 60 FPS (Física: temes 2 o 3; Matemàtiques: vectors/geometria)
                if mostrar_visualitzador_en_tema(assig_actual, apunt["Tema"], idx_actual):
                    with st.expander("📐 Laboratori interactiu (60 FPS)", expanded=False):
                        if assig_actual == "Física":
                            render_laboratori_fisica_60fps()
                        else:
                            render_laboratori_mates_60fps()

                # Contingut principal de l'apunt
                st.markdown(contingut_render, unsafe_allow_html=True)

                # Navegació seqüencial inferior
                st.markdown("---")
                nav1, nav2, nav3 = st.columns([2, 1, 2])
                with nav1:
                    if idx_actual > 0:
                        prev_t = temes_assig[idx_actual - 1]
                        if st.button(f"← {prev_t['Tema']}", use_container_width=True):
                            obrir_tema(assig_actual, prev_t["id"])
                            st.rerun()
                with nav2:
                    if st.button("🏠 Inici", use_container_width=True):
                        anar_a_inici()
                        st.rerun()
                with nav3:
                    if idx_actual < len(temes_assig) - 1:
                        next_t = temes_assig[idx_actual + 1]
                        if st.button(f"{next_t['Tema']} →", use_container_width=True):
                            obrir_tema(assig_actual, next_t["id"])
                            st.rerun()

            if col_xat is not None:
                with col_xat:
                    render_panell_tutor_ia(apunt, assig_actual, estil, mida=mida_actual)

# ==============================================================================
# 10. PEU DE PÀGINA FORMAL (COPYRIGHT)
# ==============================================================================
st.markdown(
    """
    <div class="footer-copyright">
        © 2026 Gerard Freixa Casals i Ricard Serradell Rosell · Tots els drets reservats.
    </div>
    """,
    unsafe_allow_html=True,
)
