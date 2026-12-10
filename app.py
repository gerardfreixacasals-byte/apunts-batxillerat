import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Apunts 1r Batxillerat", page_icon="📚", layout="wide")

@st.cache_resource
def iniciar_supabase():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

supabase = iniciar_supabase()

st.title("📚 Apunts 1r Batxillerat")

# Llegir apunts ordenats cronològicament
resposta = supabase.table("Apunts 1r batxillerat").select("*").order("created_at", desc=False).execute()
dades = resposta.data

if not dades:
    st.info("Encara no hi ha apunts pujats. Executa el teu script de Python per publicar el primer.")
else:
    st.sidebar.header("🗂️ Navegació")
    
    # NIVELL 1: Assignatura (ex: Física)
    assignatures = sorted(list({item["Assignatura"] for item in dades if item.get("Assignatura")}))
    assignatura_elegida = st.sidebar.selectbox("1. Assignatura:", ["Totes"] + assignatures)

    filtrats = dades
    if assignatura_elegida != "Totes":
        filtrats = [a for a in filtrats if a.get("Assignatura") == assignatura_elegida]

    # NIVELL 2: Subapartat / Tema (ex: 1. Magnituds)
    temes = sorted(list({item["Tema"] for item in filtrats if item.get("Tema")}))
    tema_elegit = st.sidebar.selectbox("2. Subapartat (Tema):", ["Tots"] + temes)

    if tema_elegit != "Tots":
        filtrats = [a for a in filtrats if a.get("Tema") == tema_elegit]

    # Cercador de paraules clau
    cerca = st.sidebar.text_input("🔍 Cercar dins dels apunts:")
    if cerca:
        c = cerca.lower()
        filtrats = [
            a for a in filtrats
            if c in a.get("Tema", "").lower() or c in a.get("Contingut", "").lower()
        ]

    # Capçalera estil "Física — 1. Magnituds"
    titol_seccio = assignatura_elegida if assignatura_elegida != "Totes" else "Totes les assignatures"
    if tema_elegit != "Tots":
        titol_seccio += f" — {tema_elegit}"
    st.header(titol_seccio)
    st.caption(f"Mostrant {len(filtrats)} bloc(s) d'apunts")

    # Agrupar els apunts per subapartat (Tema)
    temes_visibles = sorted(list({item.get("Tema", "Sense tema") for item in filtrats}))

    for tema in temes_visibles:
        apunts_del_tema = [a for a in filtrats if a.get("Tema", "Sense tema") == tema]
        etiqueta_carpeta = f"📂 {tema}" if assignatura_elegida != "Totes" else f"📂 {apunts_del_tema[0]['Assignatura']} — {tema}"
        
        with st.expander(etiqueta_carpeta, expanded=(tema_elegit != "Tots" or bool(cerca))):
            for i, apunt in enumerate(apunts_del_tema):
                data = apunt.get("created_at", "")[:10]
                st.caption(f"✍️ Autor: {apunt.get('Autor', 'Anònim')} | 📅 {data}")
                st.markdown(apunt["Contingut"], unsafe_allow_html=True)
                if i < len(apunts_del_tema) - 1:
                    st.divider()
