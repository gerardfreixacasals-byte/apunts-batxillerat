import re
import unicodedata
import streamlit as st
import streamlit.components.v1 as components
from supabase import create_client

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
    "Català": {
        "color": "#D9381E",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="24" height="16" fill="#FCDD09"/>
            <rect y="1.78" width="24" height="1.78" fill="#DA121A"/>
            <rect y="5.33" width="24" height="1.78" fill="#DA121A"/>
            <rect y="8.89" width="24" height="1.78" fill="#DA121A"/>
            <rect y="12.44" width="24" height="1.78" fill="#DA121A"/>
        </svg>""",
    },
    "Castellà": {
        "color": "#C60B1E",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="24" height="16" fill="#AA151B"/>
            <rect y="4" width="24" height="8" fill="#F1BF00"/>
        </svg>""",
    },
    "Anglès": {
        "color": "#1D4ED8",
        "svg": """<svg width="24" height="16" viewBox="0 0 60 40" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.18);vertical-align:middle;">
            <rect width="60" height="40" fill="#012169"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#FFF" stroke-width="8"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#C8102E" stroke-width="4"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#FFF" stroke-width="13"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#C8102E" stroke-width="8"/>
        </svg>""",
    },
    "Física": {
        "color": "#0284C7",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2" style="vertical-align:middle;">
            <circle cx="12" cy="12" r="2.2" fill="#0284C7"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(-30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(90 12 12)"/>
        </svg>""",
    },
    "Matemàtiques": {
        "color": "#7C3AED",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" style="vertical-align:middle;">
            <path d="M4 7h16M9 7v11c0 1-1 2-2 2M15 7v9c0 2 1 3 3 3"/>
        </svg>""",
    },
    "Química": {
        "color": "#059669",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M9 3h6M10 3v5l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/>
            <path d="M7.5 14h9"/>
        </svg>""",
    },
    "Filosofia": {
        "color": "#D97706",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M12 2a7 7 0 0 1 4 12.7V17H8v-2.3A7 7 0 0 1 12 2z"/>
            <path d="M9 21h6"/>
        </svg>""",
    },
}

DEFAULT_ESTIL = {
    "color": "#475569",
    "svg": """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#475569" stroke-width="2" style="vertical-align:middle;">
        <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>
        <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
    </svg>""",
}


def get_estil(assignatura: str) -> dict:
    return ESTILS_ASSIGNATURES.get(assignatura, DEFAULT_ESTIL)


# ==============================================================================
# 2. SISTEMA DE DISSENY SAAS (TIPOGRAFIES, NETEJA STREAMLIT I @media print)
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
        max-width: 1140px;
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
        background: rgba(2, 132, 199, 0.12);
        color: #0284C7;
        border: 1px solid rgba(2, 132, 199, 0.28);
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
        border-left: 4px solid #0284C7 !important;
        background: rgba(2, 132, 199, 0.06);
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
        border-left: 4px solid #0284C7;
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
    unsafe_allow_
