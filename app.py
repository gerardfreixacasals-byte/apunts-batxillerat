import math
import re
import unicodedata
import streamlit as st
import streamlit.components.v1 as components
from supabase import create_client

# ==============================================================================
# 1. CONFIGURACIÓ DE PÀGINA I CONNEXIÓ SUPABASE
# ==============================================================================
st.set_page_config(
    page_title="Apunts 1r Batxillerat · GEFRCA",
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

# Colors temàtics i icones/banderes vectorials (SVG) per assignatura
ESTILS_ASSIGNATURES = {
    "Català": {
        "color": "#D9381E",
        "bg": "#FEF2F2",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.15);vertical-align:middle;">
            <rect width="24" height="16" fill="#FCDD09"/>
            <rect y="1.78" width="24" height="1.78" fill="#DA121A"/>
            <rect y="5.33" width="24" height="1.78" fill="#DA121A"/>
            <rect y="8.89" width="24" height="1.78" fill="#DA121A"/>
            <rect y="12.44" width="24" height="1.78" fill="#DA121A"/>
        </svg>""",
    },
    "Castellà": {
        "color": "#C60B1E",
        "bg": "#FFF1F2",
        "svg": """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.15);vertical-align:middle;">
            <rect width="24" height="16" fill="#AA151B"/>
            <rect y="4" width="24" height="8" fill="#F1BF00"/>
        </svg>""",
    },
    "Anglès": {
        "color": "#1D4ED8",
        "bg": "#EFF6FF",
        "svg": """<svg width="24" height="16" viewBox="0 0 60 40" style="border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.15);vertical-align:middle;">
            <rect width="60" height="40" fill="#012169"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#FFF" stroke-width="8"/>
            <path d="M0,0 L60,40 M60,0 L0,40" stroke="#C8102E" stroke-width="4"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#FFF" stroke-width="13"/>
            <path d="M30,0 V40 M0,20 H60" stroke="#C8102E" stroke-width="8"/>
        </svg>""",
    },
    "Física": {
        "color": "#0284C7",
        "bg": "#F0F9FF",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2" style="vertical-align:middle;">
            <circle cx="12" cy="12" r="2.2" fill="#0284C7"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(-30 12 12)"/>
            <ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(90 12 12)"/>
        </svg>""",
    },
    "Matemàtiques": {
        "color": "#7C3AED",
        "bg": "#F5F3FF",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" style="vertical-align:middle;">
            <path d="M4 7h16M9 7v11c0 1-1 2-2 2M15 7v9c0 2 1 3 3 3"/>
        </svg>""",
    },
    "Química": {
        "color": "#059669",
        "bg": "#ECFDF5",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M9 3h6M10 3v5l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/>
            <path d="M7.5 14h9"/>
        </svg>""",
    },
    "Filosofia": {
        "color": "#D97706",
        "bg": "#FFFBEB",
        "svg": """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;">
            <path d="M12 2a7 7 0 0 1 4 12.7V17H8v-2.3A7 7 0 0 1 12 2z"/>
            <path d="M9 21h6"/>
        </svg>""",
    },
}

DEFAULT_ESTIL = {
    "color": "#475569",
    "bg": "#F8FAFC",
    "svg": """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#475569" stroke-width="2" style="vertical-align:middle;">
        <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>
        <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
    </svg>""",
}


def get_estil(assignatura: str) -> dict:
    return ESTILS_ASSIGNATURES.get(assignatura, DEFAULT_ESTIL)


# ==============================================================================
# 2. ESTILS CSS GLOBALS I MODE D'IMPRESSIÓ (@media print)
# ==============================================================================
st.markdown(
    """
<style>
    /* Millora tipogràfica i espaiat */
    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 3rem;
        max-width: 1120px;
    }

    /* Targetes del Dashboard */
    .subject-card {
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 12px;
        padding: 1rem 1.15rem;
        margin-bottom: 0.4rem;
        background: var(--secondary-background-color);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .subject-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
    }
    .progress-track {
        width: 100%;
        height: 7px;
        background: rgba(148, 163, 184, 0.25);
        border-radius: 999px;
        overflow: hidden;
        margin: 0.55rem 0 0.35rem 0;
    }
    .progress-fill {
        height: 100%;
        border-radius: 999px;
        transition: width 0.3s ease;
    }

    /* Capçalera de tema i índex intern */
    .topic-header-card {
        border-radius: 12px;
        padding: 1.1rem 1.35rem;
        margin-bottom: 1rem;
        border: 1px solid rgba(148, 163, 184, 0.25);
        background: var(--secondary-background-color);
    }
    .toc-box {
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 10px;
        padding: 0.85rem 1.1rem;
        margin-bottom: 1.25rem;
        background: var(--secondary-background-color);
    }
    .toc-title {
        font-size: 0.85rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        opacity: 0.75;
        margin-bottom: 0.45rem;
    }
    .toc-links {
        display: flex;
        flex-wrap: wrap;
        gap: 0.45rem;
    }
    .toc-pill {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        font-size: 0.84rem;
        text-decoration: none !important;
        border: 1px solid rgba(148, 163, 184, 0.35);
        color: inherit !important;
        background: var(--background-color);
    }
    .toc-pill:hover {
        border-color: #0284C7;
        color: #0284C7 !important;
    }

    /* Estil de taules i desplegables d'autoavaluació */
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 0.9rem 0;
        font-size: 0.95rem;
    }
    th {
        background-color: rgba(148, 163, 184, 0.14);
        font-weight: 600;
    }
    th, td {
        padding: 0.55rem 0.75rem;
        border: 1px solid rgba(148, 163, 184, 0.28);
    }
    details {
        border: 1px solid rgba(148, 163, 184, 0.32);
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-top: 1.1rem;
        background: var(--secondary-background-color);
    }
    summary {
        cursor: pointer;
        font-weight: 600;
    }

    /* Resultats de cerca */
    .search-hit {
        border-left: 4px solid #0284C7;
        padding: 0.75rem 1rem;
        margin-bottom: 0.6rem;
        border-radius: 0 10px 10px 0;
        background: var(--secondary-background-color);
        border-top: 1px solid rgba(148, 163, 184, 0.2);
        border-right: 1px solid rgba(148, 163, 184, 0.2);
        border-bottom: 1px solid rgba(148, 163, 184, 0.2);
    }

    /* Peu de pàgina formal */
    .footer-copyright {
        margin-top: 2.5rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(148, 163, 184, 0.25);
        text-align: center;
        font-size: 0.85rem;
        opacity: 0.75;
    }

    /* =========================================================================
       MODE D'IMPRESSIÓ / EXPORTACIÓ PDF NETA (Ctrl+P / Cmd+P)
       ========================================================================= */
    @media print {
        [data-testid="stSidebar"],
        header[data-testid="stHeader"],
        .no-print,
        .stButton,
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
# 3. GESTIÓ DE DADES I UTILITATS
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
    for d in dades:
        if not d.get("Estat"):
            d["Estat"] = "Pendent"
    return sorted(dades, key=ordenar_tema_clau)


def actualitzar_estat_tema(tema_id: int, nou_estat: str):
    st.session_state.setdefault("estats_locals", {})[tema_id] = nou_estat
    try:
        supabase.table(TAULA).update({"Estat": nou_estat}).eq("id", tema_id).execute()
        carregar_apunts.clear()
    except Exception:
        st.session_state["avís_columna_estat"] = True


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


# ==============================================================================
# 4. VISUALITZADORS INTERACTIUS PER A FÍSICA I MATEMÀTIQUES
# ==============================================================================
def render_visualitzador_fisica():
    mode = st.radio(
        "Simulació física:",
        ["Tir parabòlic i caiguda lliure", "Moviment rectilini (MRU / MRUA)"],
        horizontal=True,
        key="vis_fis_mode",
    )

    if mode == "Tir parabòlic i caiguda lliure":
        c1, c2, c3 = st.columns(3)
        v0 = c1.slider("Velocitat inicial v₀ (m/s)", 2.0, 50.0, 20.0, 0.5)
        angle = c2.slider("Angle de llançament α (°)", 0, 90, 45, 1)
        y0 = c3.slider("Alçada inicial y₀ (m)", 0.0, 50.0, 0.0, 1.0)

        g = 9.81
        rad = math.radians(angle)
        v0x = v0 * math.cos(rad)
        v0y = v0 * math.sin(rad)

        # Temps de vol resolent y0 + v0y*t - 0.5*g*t^2 = 0
        disc = v0y**2 + 2 * g * y0
        t_vol = (v0y + math.sqrt(max(0.0, disc))) / g if g > 0 else 0.0
        t_pujada = v0y / g
        y_max = y0 + v0y * t_pujada - 0.5 * g * (t_pujada**2)
        x_max = v0x * t_vol

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Alçada màxima (y_max)", f"{y_max:.2f} m")
        m2.metric("Abast horitzontal (x_max)", f"{x_max:.2f} m")
        m3.metric("Temps de vol (t_vol)", f"{t_vol:.2f} s")
        m4.metric("Components v₀", f"({v0x:.1f}, {v0y:.1f}) m/s")

        # Generació de punts per al gràfic SVG
        n_pts = 60
        punts = []
        max_x_plot = max(x_max * 1.1, 10.0)
        max_y_plot = max(y_max * 1.15, 10.0)

        for i in range(n_pts + 1):
            t = t_vol * i / n_pts
            px = v0x * t
            py = max(0.0, y0 + v0y * t - 0.5 * g * t * t)
            punts.append((px, py))

        W, H, pad = 640, 270, 38
        def sx(val):
            return pad + (val / max_x_plot) * (W - 2 * pad)

        def sy(val):
            return H - pad - (val / max_y_plot) * (H - 2 * pad)

        poly = " ".join(f"{sx(px):.1f},{sy(py):.1f}" for px, py in punts)
        apex_x, apex_y = sx(v0x * t_pujada), sy(y_max)

        svg = f"""
        <svg viewBox="0 0 {W} {H}" style="width:100%;max-height:290px;background:#0f172a;border-radius:10px;margin-top:0.5rem;">
            <line x1="{pad}" y1="{H-pad}" x2="{W-pad}" y2="{H-pad}" stroke="#64748b" stroke-width="1.5"/>
            <line x1="{pad}" y1="{pad}" x2="{pad}" y2="{H-pad}" stroke="#64748b" stroke-width="1.5"/>
            <polyline fill="none" stroke="#38bdf8" stroke-width="3" points="{poly}"/>
            <circle cx="{apex_x:.1f}" cy="{apex_y:.1f}" r="4.5" fill="#facc15"/>
            <text x="{apex_x+6:.1f}" y="{max(apex_y-6, 18):.1f}" fill="#facc15" font-size="11" font-family="sans-serif">
                y_max = {y_max:.1f} m
            </text>
            <text x="{W-pad-55}" y="{H-12}" fill="#94a3b8" font-size="11" font-family="sans-serif">x ({max_x_plot:.0f} m)</text>
            <text x="10" y="{pad-10}" fill="#94a3b8" font-size="11" font-family="sans-serif">y ({max_y_plot:.0f} m)</text>
        </svg>
        """
        st.markdown(svg, unsafe_allow_html=True)

    else:
        c1, c2, c3 = st.columns(3)
        x0 = c1.slider("Posició inicial x₀ (m)", -20.0, 20.0, 0.0, 1.0)
        v0 = c2.slider("Velocitat inicial v₀ (m/s)", -15.0, 25.0, 5.0, 0.5)
        acc = c3.slider("Acceleració a (m/s²)", -5.0, 8.0, 2.0, 0.5)

        t_max = 10.0
        n_pts = 50
        xs = [x0 + v0 * (t_max * i / n_pts) + 0.5 * acc * ((t_max * i / n_pts) ** 2) for i in range(n_pts + 1)]
        min_x, max_x = min(min(xs), -10.0), max(max(xs), 10.0)
        if abs(max_x - min_x) < 1e-6:
            max_x += 10.0

        W, H, pad = 640, 250, 38
        def sx(t_val):
            return pad + (t_val / t_max) * (W - 2 * pad)

        def sy(x_val):
            return H - pad - ((x_val - min_x) / (max_x - min_x)) * (H - 2 * pad)

        poly = " ".join(
            f"{sx(t_max * i / n_pts):.1f},{sy(xs[i]):.1f}" for i in range(n_pts + 1)
        )
        y_zero = sy(0.0)

        svg = f"""
        <svg viewBox="0 0 {W} {H}" style="width:100%;max-height:270px;background:#0f172a;border-radius:10px;margin-top:0.5rem;">
            <line x1="{pad}" y1="{y_zero:.1f}" x2="{W-pad}" y2="{y_zero:.1f}" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4"/>
            <line x1="{pad}" y1="{pad}" x2="{pad}" y2="{H-pad}" stroke="#64748b" stroke-width="1.5"/>
            <polyline fill="none" stroke="#34d399" stroke-width="3" points="{poly}"/>
            <text x="{W-pad-45}" y="{H-12}" fill="#94a3b8" font-size="11" font-family="sans-serif">t (10 s)</text>
            <text x="10" y="{pad-10}" fill="#94a3b8" font-size="11" font-family="sans-serif">x(t) [{min_x:.0f} a {max_x:.0f} m]</text>
        </svg>
        """
        st.markdown(svg, unsafe_allow_html=True)
        st.caption(f"Posició als 10 s: **{xs[-1]:.2f} m** · Velocitat final als 10 s: **{v0 + acc * 10:.2f} m/s**")


def render_visualitzador_mates():
    mode = st.radio(
        "Eina matemàtica:",
        ["Vectors al pla (ℝ²)", "Equacions de la recta (y = mx + n)"],
        horizontal=True,
        key="vis_mat_mode",
    )

    if mode == "Vectors al pla (ℝ²)":
        c1, c2 = st.columns(2)
        with c1:
            ux = st.number_input("Vector u — component x (u₁)", -10.0, 10.0, 4.0, 0.5)
            uy = st.number_input("Vector u — component y (u₂)", -10.0, 10.0, 2.0, 0.5)
        with c2:
            vx = st.number_input("Vector v — component x (v₁)", -10.0, 10.0, -2.0, 0.5)
            vy = st.number_input("Vector v — component y (v₂)", -10.0, 10.0, 3.0, 0.5)

        mod_u = math.hypot(ux, uy)
        mod_v = math.hypot(vx, vy)
        prod_esc = ux * vx + uy * vy
        sx_vec, sy_vec = ux + vx, uy + vy

        if mod_u > 0 and mod_v > 0:
            cos_a = max(-1.0, min(1.0, prod_esc / (mod_u * mod_v)))
            angle_deg = math.degrees(math.acos(cos_a))
            angle_str = f"{angle_deg:.2f}°"
        else:
            angle_str = "Indefinit (vector nul)"

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("|u| / |v|", f"{mod_u:.2f} / {mod_v:.2f}")
        m2.metric("Suma u + v", f"({sx_vec:.1f}, {sy_vec:.1f})")
        m3.metric("Producte escalar u·v", f"{prod_esc:.2f}")
        m4.metric("Angle entre u i v", angle_str)

        W, H = 560, 280
        cx, cy = W / 2, H / 2
        escala = 11.0

        def px(x):
            return cx + x * escala

        def py(y):
            return cy - y * escala

        svg = f"""
        <svg viewBox="0 0 {W} {H}" style="width:100%;max-height:300px;background:#0f172a;border-radius:10px;margin-top:0.5rem;">
            <defs>
                <marker id="arrowU" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L7,3 z" fill="#38bdf8"/>
                </marker>
                <marker id="arrowV" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L7,3 z" fill="#f472b6"/>
                </marker>
                <marker id="arrowS" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L7,3 z" fill="#a78bfa"/>
                </marker>
            </defs>
            <line x1="20" y1="{cy}" x2="{W-20}" y2="{cy}" stroke="#475569" stroke-width="1"/>
            <line x1="{cx}" y1="15" x2="{cx}" y2="{H-15}" stroke="#475569" stroke-width="1"/>
            <line x1="{cx}" y1="{cy}" x2="{px(ux):.1f}" y2="{py(uy):.1f}" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowU)"/>
            <line x1="{cx}" y1="{cy}" x2="{px(vx):.1f}" y2="{py(vy):.1f}" stroke="#f472b6" stroke-width="2.5" marker-end="url(#arrowV)"/>
            <line x1="{cx}" y1="{cy}" x2="{px(sx_vec):.1f}" y2="{py(sy_vec):.1f}" stroke="#a78bfa" stroke-width="2" stroke-dasharray="4" marker-end="url(#arrowS)"/>
            <text x="16" y="24" fill="#38bdf8" font-size="12" font-family="sans-serif">u = ({ux:.1f}, {uy:.1f})</text>
            <text x="16" y="42" fill="#f472b6" font-size="12" font-family="sans-serif">v = ({vx:.1f}, {vy:.1f})</text>
            <text x="16" y="60" fill="#a78bfa" font-size="12" font-family="sans-serif">u + v = ({sx_vec:.1f}, {sy_vec:.1f})</text>
        </svg>
        """
        st.markdown(svg, unsafe_allow_html=True)

    else:
        c1, c2 = st.columns(2)
        m_val = c1.slider("Pendent (m)", -5.0, 5.0, 1.5, 0.25)
        n_val = c2.slider("Ordenada a l'origen (n)", -8.0, 8.0, 2.0, 0.5)

        st.markdown(
            f"**Explícita:** $y = {m_val}x + ({n_val})$ &nbsp;|&nbsp; "
            f"**Vector director:** $\\vec{{u}} = (1, {m_val})$ &nbsp;|&nbsp; "
            f"**General:** ${m_val}x - y + ({n_val}) = 0$"
        )

        W, H = 560, 260
        cx, cy = W / 2, H / 2
        escala = 13.0
        x1, x2 = -15.0, 15.0
        y1, y2 = m_val * x1 + n_val, m_val * x2 + n_val

        svg = f"""
        <svg viewBox="0 0 {W} {H}" style="width:100%;max-height:280px;background:#0f172a;border-radius:10px;margin-top:0.4rem;">
            <line x1="20" y1="{cy}" x2="{W-20}" y2="{cy}" stroke="#475569" stroke-width="1"/>
            <line x1="{cx}" y1="15" x2="{cx}" y2="{H-15}" stroke="#475569" stroke-width="1"/>
            <line x1="{cx + x1*escala:.1f}" y1="{cy - y1*escala:.1f}" x2="{cx + x2*escala:.1f}" y2="{cy - y2*escala:.1f}" stroke="#c084fc" stroke-width="3"/>
            <circle cx="{cx:.1f}" cy="{cy - n_val*escala:.1f}" r="4.5" fill="#facc15"/>
            <text x="{cx + 8:.1f}" y="{cy - n_val*escala - 6:.1f}" fill="#facc15" font-size="11" font-family="sans-serif">(0, {n_val})</text>
        </svg>
        """
        st.markdown(svg, unsafe_allow_html=True)


# ==============================================================================
# 5. ESTAT DE NAVEGACIÓ I CARREGA DE DADES
# ==============================================================================
if "vista" not in st.session_state:
    st.session_state["vista"] = "inici"  # "inici", "tema", "nou", "editar"
if "assignatura_sel" not in st.session_state:
    st.session_state["assignatura_sel"] = ASSIGNATURES_BASE[0]
if "tema_id_sel" not in st.session_state:
    st.session_state["tema_id_sel"] = None
if "editor_autenticat" not in st.session_state:
    st.session_state["editor_autenticat"] = False

tots_apunts = carregar_apunts()
estats_locals = st.session_state.get("estats_locals", {})
for a in tots_apunts:
    if a["id"] in estats_locals:
        a["Estat"] = estats_locals[a["id"]]

assignatures_disponibles = sorted(
    set(ASSIGNATURES_BASE) | {a["Assignatura"] for a in tots_apunts if a.get("Assignatura")}
)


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


# ==============================================================================
# 6. BARRA LATERAL (NAVEGACIÓ, ACCESSOS I SEGURETAT EDITOR)
# ==============================================================================
with st.sidebar:
    st.markdown("### 📘 Apunts 1r Batxillerat")
    if st.button("🏠 Pantalla d'inici (Resum)", use_container_width=True):
        st.session_state["vista"] = "inici"
        st.rerun()

    st.markdown("---")
    st.markdown("**Assignatures**")
    for assig in assignatures_disponibles:
        n_temes = sum(1 for a in tots_apunts if a["Assignatura"] == assig)
        actiu = st.session_state["vista"] != "inici" and st.session_state["assignatura_sel"] == assig
        label = f"{'▸ ' if actiu else ''}{assig} ({n_temes})"
        if st.button(label, key=f"nav_{assig}", use_container_width=True):
            obrir_tema(assig)
            st.rerun()

    st.markdown("---")
    # Control d'accés Mode Lector vs. Mode Editor
    with st.expander("🔐 Mode Editor (Contrasenya)", expanded=st.session_state["editor_autenticat"]):
        contrasenya_correcta = st.secrets.get("EDITOR_PASSWORD", "gefrca2026")
        if not st.session_state["editor_autenticat"]:
            pwd = st.text_input("Contrasenya d'editor", type="password", key="pwd_input")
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
                    st.session_state["vista"] = "inici"
                st.rerun()


# ==============================================================================
# 7. CERCADOR TRANSVERSAL GLOBAL (SEMPRE VISIBLE A DALT)
# ==============================================================================
cerca = st.text_input(
    "🔍 Cerca transversal a tots els apunts",
    placeholder="Cerca fórmules, conceptes o temes a totes les assignatures (ex: Ruffini, MRUA, hipèrbaton, vector)...",
    key="cerca_global",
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
# 8. VISTES PRINCIPALS: INICI / LECTURA DE TEMA / CREAR / EDITAR
# ==============================================================================
if st.session_state.get("avís_columna_estat"):
    st.warning(
        "Per desar l'estat de progrés permanentment a Supabase, executa al SQL Editor: "
        "`ALTER TABLE \"Apunts 1r batxillerat\" ADD COLUMN IF NOT EXISTS \"Estat\" text DEFAULT 'Pendent';`"
    )

# ------------------------------------------------------------------------------
# VISTA A: PANTALLA D'INICI (DASHBOARD GENERAL)
# ------------------------------------------------------------------------------
if st.session_state["vista"] == "inici":
    st.markdown("## 📚 Tauler general d'apunts — 1r de Batxillerat")
    st.caption("Selecciona una assignatura per consultar els esquemes, fórmules, visualitzadors i autoavaluacions.")

    total_temes = len(tots_apunts)
    dominats = sum(1 for a in tots_apunts if a.get("Estat") == "Dominat")
    repassant = sum(1 for a in tots_apunts if a.get("Estat") == "Repassant")
    pct_global = int(round((dominats / total_temes) * 100)) if total_temes else 0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total de temes", total_temes)
    m2.metric("Dominats", dominats)
    m3.metric("En repàs", repassant)
    m4.metric("Progrés global", f"{pct_global}%")

    st.markdown("### Assignatures")
    cols = st.columns(3)
    for i, assig in enumerate(assignatures_disponibles):
        temes_a = [a for a in tots_apunts if a["Assignatura"] == assig]
        n_t = len(temes_a)
        n_dom = sum(1 for a in temes_a if a.get("Estat") == "Dominat")
        pct = int(round((n_dom / n_t) * 100)) if n_t else 0
        ultim_tema = temes_a[-1]["Tema"] if temes_a else "Sense temes publicats encara"
        estil = get_estil(assig)

        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="subject-card" style="border-top: 4px solid {estil['color']};">
                    <div style="display:flex;justify-content:space-between;align-items:center;">
                        <span style="font-size:1.12rem;font-weight:700;">
                            {estil['svg']} &nbsp;{assig}
                        </span>
                        <span style="font-size:0.8rem;font-weight:600;padding:2px 8px;border-radius:999px;background:{estil['color']}22;color:{estil['color']};">
                            {n_t} {'tema' if n_t == 1 else 'temes'}
                        </span>
                    </div>
                    <div class="progress-track">
                        <div class="progress-fill" style="width:{pct}%;background:{estil['color']};"></div>
                    </div>
                    <div style="font-size:0.8rem;opacity:0.78;margin-bottom:0.35rem;">
                        Progrés: <b>{n_dom}/{n_t}</b> dominats ({pct}%)
                    </div>
                    <div style="font-size:0.84rem;opacity:0.88;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                        Últim: {ultim_tema}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(f"Obrir {assig} →", key=f"card_btn_{assig}", use_container_width=True):
                obrir_tema(assig)
                st.rerun()

# ------------------------------------------------------------------------------
# VISTA B: CREAR NOU APUNT (NOMÉS MODE EDITOR)
# ------------------------------------------------------------------------------
elif st.session_state["vista"] == "nou" and st.session_state["editor_autenticat"]:
    st.markdown("## ➕ Afegir nou tema")
    with st.form("form_nou_apunt"):
        assig_nou = st.selectbox("Assignatura", assignatures_disponibles)
        tema_nou = st.text_input("Títol del tema (ex: 3. Dinàmica i lleis de Newton)")
        contingut_nou = st.text_area("Contingut en Markdown i LaTeX", height=360)
        c1, c2 = st.columns(2)
        desar = c1.form_submit_button("Desar apunt", use_container_width=True)
        cancel = c2.form_submit_button("Cancel·lar", use_container_width=True)

        if desar:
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
                            "Estat": "Pendent",
                        }
                    )
                    .execute()
                )
                carregar_apunts.clear()
                nou_id = res.data[0]["id"] if res.data else None
                st.session_state["assignatura_sel"] = assig_nou
                st.session_state["tema_id_sel"] = nou_id
                st.session_state["vista"] = "tema"
                st.rerun()
        elif cancel:
            st.session_state["vista"] = "inici"
            st.rerun()

# ------------------------------------------------------------------------------
# VISTA C: EDITAR APUNT EXISTENT (NOMÉS MODE EDITOR)
# ------------------------------------------------------------------------------
elif st.session_state["vista"] == "editar" and st.session_state["editor_autenticat"]:
    apunt_actual = next((a for a in tots_apunts if a["id"] == st.session_state["tema_id_sel"]), None)
    if not apunt_actual:
        st.session_state["vista"] = "inici"
        st.rerun()

    st.markdown(f"## ✏️ Editant: {apunt_actual['Tema']}")
    with st.form("form_editar_apunt"):
        assig_ed = st.selectbox(
            "Assignatura",
            assignatures_disponibles,
            index=assignatures_disponibles.index(apunt_actual["Assignatura"]),
        )
        tema_ed = st.text_input("Títol del tema", value=apunt_actual["Tema"])
        contingut_ed = st.text_area("Contingut en Markdown i LaTeX", value=apunt_actual["Contingut"], height=400)
        c1, c2 = st.columns(2)
        desar = c1.form_submit_button("Desar canvis", use_container_width=True)
        cancel = c2.form_submit_button("Cancel·lar", use_container_width=True)

        if desar:
            supabase.table(TAULA).update(
                {
                    "Assignatura": assig_ed,
                    "Tema": tema_ed.strip(),
                    "Autor": "Gerard",
                    "Contingut": contingut_ed.strip(),
                }
            ).eq("id", apunt_actual["id"]).execute()
            carregar_apunts.clear()
            st.session_state["assignatura_sel"] = assig_ed
            st.session_state["vista"] = "tema"
            st.rerun()
        elif cancel:
            st.session_state["vista"] = "tema"
            st.rerun()

# ------------------------------------------------------------------------------
# VISTA D: LECTURA D'ASSIGNATURA I TEMA
# ------------------------------------------------------------------------------
else:
    assig_actual = st.session_state["assignatura_sel"]
    estil = get_estil(assig_actual)
    temes_assig = [a for a in tots_apunts if a["Assignatura"] == assig_actual]

    if not temes_assig:
        st.markdown(f"## {estil['svg']} &nbsp;{assig_actual}", unsafe_allow_html=True)
        st.info("Encara no hi ha apunts publicats per a aquesta assignatura.")
        if st.button("← Tornar a l'inici"):
            st.session_state["vista"] = "inici"
            st.rerun()
    else:
        ids_temes = [t["id"] for t in temes_assig]
        if st.session_state["tema_id_sel"] not in ids_temes:
            st.session_state["tema_id_sel"] = ids_temes[0]

        idx_actual = ids_temes.index(st.session_state["tema_id_sel"])
        apunt = temes_assig[idx_actual]

        # Selector superior de tema dins l'assignatura + Botó d'impressió
        col_sel, col_print = st.columns([4, 1])
        with col_sel:
            opcions = {t["id"]: t["Tema"] for t in temes_assig}
            nou_id = st.selectbox(
                "Selecciona el tema:",
                options=ids_temes,
                index=idx_actual,
                format_func=lambda x: opcions[x],
                label_visibility="collapsed",
            )
            if nou_id != apunt["id"]:
                st.session_state["tema_id_sel"] = nou_id
                st.rerun()

        with col_print:
            if st.button("🖨️ Imprimir / PDF", use_container_width=True, help="Obre el diàleg d'impressió neta per desar en PDF"):
                components.html("<script>window.parent.print();</script>", height=0)

        # Capçalera visual del tema
        autor_txt = apunt.get("Autor") or "Gerard"
        st.markdown(
            f"""
            <div class="topic-header-card" style="border-left: 5px solid {estil['color']};">
                <div style="font-size:0.9rem;font-weight:700;color:{estil['color']};margin-bottom:0.2rem;">
                    {estil['svg']} &nbsp;{assig_actual} · Tema {idx_actual + 1} de {len(temes_assig)}
                </div>
                <h2 style="margin:0.1rem 0 0.35rem 0;">{apunt['Tema']}</h2>
                <div style="font-size:0.85rem;opacity:0.75;">✏️ {autor_txt}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Barra de control de progrés + Botons d'edició (si Mode Editor està actiu)
        estats_opcions = ["Pendent", "Repassant", "Dominat"]
        estat_actual = apunt.get("Estat") if apunt.get("Estat") in estats_opcions else "Pendent"

        col_prog, col_ed = st.columns([3, 2])
        with col_prog:
            nou_estat = st.radio(
                "Estat d'estudi:",
                options=estats_opcions,
                index=estats_opcions.index(estat_actual),
                horizontal=True,
                key=f"estat_radio_{apunt['id']}",
            )
            if nou_estat != estat_actual:
                actualitzar_estat_tema(apunt["id"], nou_estat)
                st.rerun()

        with col_ed:
            if st.session_state["editor_autenticat"]:
                b1, b2 = st.columns(2)
                if b1.button("✏️ Editar", use_container_width=True):
                    st.session_state["vista"] = "editar"
                    st.rerun()
                if b2.button("🗑️ Eliminar", use_container_width=True):
                    supabase.table(TAULA).delete().eq("id", apunt["id"]).execute()
                    carregar_apunts.clear()
                    st.session_state["tema_id_sel"] = None
                    st.rerun()

        # Preparar contingut i índex intern automàtic
        contingut_render, seccions = preparar_contingut_amb_index(apunt.get("Contingut", ""))

        if len(seccions) >= 2:
            pills_html = "".join(
                f'<a class="toc-pill" href="#{ancora}">{titol}</a>' for titol, ancora in seccions
            )
            st.markdown(
                f"""
                <div class="toc-box">
                    <div class="toc-title">Índex del tema</div>
                    <div class="toc-links">{pills_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Visualitzador interactiu integrat per a Física i Matemàtiques
        if assig_actual in ("Física", "Matemàtiques"):
            with st.expander("📐 Visualitzador interactiu de laboratori", expanded=False):
                if assig_actual == "Física":
                    render_visualitzador_fisica()
                else:
                    render_visualitzador_mates()

        # Contingut principal de l'apunt
        st.markdown(contingut_render, unsafe_allow_html=True)

        # Navegació seqüencial inferior
        st.markdown("---")
        nav1, nav2, nav3 = st.columns([2, 1, 2])
        with nav1:
            if idx_actual > 0:
                prev_t = temes_assig[idx_actual - 1]
                if st.button(f"← {prev_t['Tema']}", use_container_width=True):
                    st.session_state["tema_id_sel"] = prev_t["id"]
                    st.rerun()
        with nav2:
            if st.button("🏠 Inici", use_container_width=True):
                st.session_state["vista"] = "inici"
                st.rerun()
        with nav3:
            if idx_actual < len(temes_assig) - 1:
                next_t = temes_assig[idx_actual + 1]
                if st.button(f"{next_t['Tema']} →", use_container_width=True):
                    st.session_state["tema_id_sel"] = next_t["id"]
                    st.rerun()

# ==============================================================================
# 9. PEU DE PÀGINA FORMAL (COPYRIGHT)
# ==============================================================================
st.markdown(
    """
    <div class="footer-copyright">
        © 2026 Gerard Freixa Casals i Ricard Serradell Rosell · Tots els drets reservats.
    </div>
    """,
    unsafe_allow_html=True,
)
