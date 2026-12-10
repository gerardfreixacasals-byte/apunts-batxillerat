import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Apunts 1r Batxillerat", page_icon="📚", layout="wide")

# Configuració visual de colors i icones per assignatura
ESTIL_ASSIGNATURES = {
    "Anglès":       {"icona": "🇬🇧", "color": "#0284c7", "classe": "tag-angles"},
    "Castellà":     {"icona": "🇪🇸", "color": "#d97706", "classe": "tag-castella"},
    "Català":       {"icona": "📚", "color": "#e11d48", "classe": "tag-catala"},
    "Filosofia":    {"icona": "🧠", "color": "#7c3aed", "classe": "tag-filosofia"},
    "Física":       {"icona": "⚛️", "color": "#4f46e5", "classe": "tag-fisica"},
    "Matemàtiques": {"icona": "📐", "color": "#059669", "classe": "tag-mates"},
    "Química":      {"icona": "🧪", "color": "#db2777", "classe": "tag-quimica"},
}

ASSIGNATURES_BASE = list(ESTIL_ASSIGNATURES.keys())

# CSS personalitzat per donar color, relleu, tipografia i alineació a l'esquerra
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Capçalera principal amb degradat */
    .hero-banner {
        background: linear-gradient(135deg, #1e1b4b 0%, #3730a3 52%, #0284c7 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: #ffffff;
        margin-bottom: 1.6rem;
        box-shadow: 0 10px 28px rgba(30, 27, 75, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(6px);
        padding: 0.28rem 0.85rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }
    .hero-title {
        font-size: 2.15rem;
        font-weight: 800;
        margin: 0 0 0.35rem 0;
        line-height: 1.2;
        color: #ffffff !important;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: rgba(255, 255, 255, 0.86);
        margin: 0 0 1.1rem 0;
    }
    .hero-stats {
        display: flex;
        flex-wrap: wrap;
        gap: 0.65rem;
    }
    .hero-stat-pill {
        background: rgba(15, 23, 42, 0.32);
        border: 1px solid rgba(255, 255, 255, 0.18);
        padding: 0.35rem 0.85rem;
        border-radius: 10px;
        font-size: 0.85rem;
        font-weight: 600;
        color: #f8fafc;
    }

    /* Amagar contenidors d'etiquetes de color */
    [data-testid="stElementContainer"]:has(.tag-color-assig),
    .element-container:has(.tag-color-assig) {
        display: none !important;
    }

    /* Botons d'assignatura estil targeta i alineats a l'esquerra */
    [data-testid="stButton"] button,
    [data-testid="stBaseButton-secondary"] {
        justify-content: flex-start !important;
        text-align: left !important;
        padding: 0.95rem 1.25rem !important;
        border-radius: 14px !important;
        border: 1px solid rgba(148, 163, 184, 0.28) !important;
        border-left: 6px solid #6366f1 !important;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04) !important;
        transition: all 0.18s ease-in-out !important;
        min-height: 3.3rem !important;
    }
    [data-testid="stButton"] button:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.09) !important;
        border-color: rgba(99, 102, 241, 0.45) !important;
    }
    [data-testid="stButton"] button div,
    [data-testid="stBaseButton-secondary"] div,
    [data-testid="stButton"] button p,
    [data-testid="stBaseButton-secondary"] p {
        justify-content: flex-start !important;
        text-align: left !important;
        font-weight: 700 !important;
        font-size: 1.03rem !important;
    }

    /* Colors específics de vora esquerra per a cada assignatura */
    [data-testid="stElementContainer"]:has(.tag-angles) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-angles) + .element-container button {
        border-left-color: #0284c7 !important;
    }
    [data-testid="stElementContainer"]:has(.tag-castella) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-castella) + .element-container button {
        border-left-color: #d97706 !important;
    }
    [data-testid="stElementContainer"]:has(.tag-catala) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-catala) + .element-container button {
        border-left-color: #e11d48 !important;
    }
    [data-testid="stElementContainer"]:has(.tag-filosofia) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-filosofia) + .element-container button {
        border-left-color: #7c3aed !important;
    }
    [data-testid="stElementContainer"]:has(.tag-fisica) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-fisica) + .element-container button {
        border-left-color: #4f46e5 !important;
    }
    [data-testid="stElementContainer"]:has(.tag-mates) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-mates) + .element-container button {
        border-left-color: #059669 !important;
    }
    [data-testid="stElementContainer"]:has(.tag-quimica) + [data-testid="stElementContainer"] button,
    .element-container:has(.tag-quimica) + .element-container button {
        border-left-color: #db2777 !important;
    }

    /* Desplegables d'apartats (Expanders) més elegants */
    [data-testid="stExpander"] {
        border-radius: 13px !important;
        border: 1px solid rgba(148, 163, 184, 0.28) !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03) !important;
        margin-bottom: 0.65rem !important;
        overflow: hidden;
    }
    [data-testid="stExpander"] summary {
        font-weight: 600 !important;
        font-size: 0.98rem !important;
        padding: 0.75rem 1rem !important;
    }

    /* Píndoles d'autor i data dins dels apunts */
    .meta-apunt {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-bottom: 0.9rem;
    }
    .meta-pill {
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
    }

    /* Estil per a les fitxes desplegables de repàs (<details>) dins els apunts */
    details {
        background: rgba(99, 102, 241, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.22);
        border-left: 4px solid #6366f1;
        border-radius: 10px;
        padding: 0.65rem 1rem;
        margin: 0.65rem 0;
    }
    details summary {
        cursor: pointer;
        font-weight: 700;
        color: #4338ca;
    }
    details[open] summary {
        margin-bottom: 0.55rem;
        padding-bottom: 0.4rem;
        border-bottom: 1px dashed rgba(99, 102, 241, 0.25);
    }

    /* Estil per a cites / quadres d'atenció (>) i taules Markdown */
    blockquote {
        border-left: 4px solid #0284c7 !important;
        background: rgba(2, 132, 199, 0.06);
        padding: 0.6rem 1rem !important;
        border-radius: 0 10px 10px 0;
        margin: 0.75rem 0 !important;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin: 0.8rem 0;
        border-radius: 10px;
        overflow: hidden;
    }
    th {
        background: rgba(79, 70, 229, 0.12);
        font-weight: 700;
        text-align: left;
    }
    th, td {
        padding: 0.55rem 0.8rem;
        border: 1px solid rgba(148, 163, 184, 0.25);
    }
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

# Capçalera visual atractiva
st.markdown(
    f"""
    <div class="hero-banner">
        <div class="hero-badge">✨ Curs · 1r de Batxillerat</div>
        <h1 class="hero-title">📚 Apunts 1r Batxillerat</h1>
        <p class="hero-subtitle">Espai compartit d'esquemes, teoria i exercicis resolts per preparar els exàmens.</p>
        <div class="hero-stats">
            <span class="hero-stat-pill">🗂️ {len(assignatures)} Assignatures</span>
            <span class="hero-stat-pill">📑 {total_temes} Apartats</span>
            <span class="hero-stat-pill">📝 {len(dades)} Blocs d'apunts</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Barra lateral de navegació
st.sidebar.markdown("## 🧭 Navegació")
st.sidebar.caption("Filtra per matèria, tema o paraula clau")

# NIVELL 1: Assignatura
assignatura_elegida = st.sidebar.selectbox("1. Assignatura:", ["Totes"] + assignatures)

filtrats = dades
tema_elegit = "Tots"

# NIVELL 2: Tema (només apareix al menú lateral quan l'assignatura triada ja té apartats)
if assignatura_elegida != "Totes":
    filtrats = [a for a in filtrats if a.get("Assignatura") == assignatura_elegida]
    temes = sorted(list({item["Tema"] for item in filtrats if item.get("Tema")}))
    if temes:
        tema_elegit = st.sidebar.selectbox("2. Tema:", ["Tots"] + temes)
        if tema_elegit != "Tots":
            filtrats = [a for a in filtrats if a.get("Tema") == tema_elegit]

# Cercador de paraules clau
cerca = st.sidebar.text_input("🔍 Cercar dins dels apunts:", placeholder="Ex: sintaxi, derivades, Kant...")
if cerca:
    c = cerca.lower()
    filtrats = [
        a for a in filtrats
        if c in a.get("Tema", "").lower() or c in a.get("Contingut", "").lower()
    ]

st.sidebar.divider()
st.sidebar.info("💡 **Consell:** Clica qualsevol assignatura per desplegar-ne els temes i repassar amb les preguntes ocultes.")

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

# VISTA 1: "Totes" -> Surten totes les assignatures amb color i alineades a l'esquerra
if assignatura_elegida == "Totes":
    st.subheader("📖 Totes les assignatures")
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

        # Etiqueta invisible per aplicar el color de vora propi de cada assignatura
        st.markdown(f'<div class="tag-color-assig {info_estil["classe"]}"></div>', unsafe_allow_html=True)

        if st.button(
            f"{simbol}   {info_estil['icona']}  {assig}   ·   {etiqueta_comptador}",
            key=f"btn_{assig}",
            use_container_width=True,
        ):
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
                        with st.expander(f"📄  {tema}", expanded=bool(cerca)):
                            mostrar_blocs_apunts(apunts_tema)

# VISTA 2: Assignatura concreta al menú lateral
else:
    info_estil = ESTIL_ASSIGNATURES.get(assignatura_elegida, {"icona": "📘", "color": "#6366f1"})
    titol_seccio = f"{info_estil['icona']} {assignatura_elegida}"
    if tema_elegit != "Tots":
        titol_seccio += f" — {tema_elegit}"
    st.subheader(titol_seccio)

    if not filtrats:
        st.info("Encara no hi ha apartats pujats en aquesta assignatura.")
    else:
        st.caption(f"Mostrant {len(filtrats)} bloc(s) d'apunts")
        temes_visibles = sorted(list({item.get("Tema", "Sense tema") for item in filtrats}))

        for tema in temes_visibles:
            apunts_del_tema = [a for a in filtrats if a.get("Tema", "Sense tema") == tema]
            with st.expander(f"📄  {tema}", expanded=(tema_elegit != "Tots" or bool(cerca))):
                mostrar_blocs_apunts(apunts_del_tema)
