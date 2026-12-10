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
    
    # NIVELL 1: Assignatura
    assignatures = sorted(list({item["Assignatura"] for item in dades if item.get("Assignatura")}))
    assignatura_elegida = st.sidebar.selectbox("1. Assignatura:", ["Totes"] + assignatures)

    filtrats = dades
    tema_elegit = "Tots"

    # NIVELL 2: Tema (només apareix al menú lateral quan s'ha triat una assignatura concreta)
    if assignatura_elegida != "Totes":
        filtrats = [a for a in filtrats if a.get("Assignatura") == assignatura_elegida]
        temes = sorted(list({item["Tema"] for item in filtrats if item.get("Tema")}))
        tema_elegit = st.sidebar.selectbox("2. Tema:", ["Tots"] + temes)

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

    # VISTA 1: "Totes" -> Clica una assignatura i s'obren els desplegables dels seus apartats
    if assignatura_elegida == "Totes":
        st.header("Totes les assignatures")
        st.caption("Clica una assignatura per desplegar-ne els apartats")

        assignatures_visibles = sorted(list({item.get("Assignatura", "Sense assignatura") for item in filtrats}))

        for assig in assignatures_visibles:
            estat_clau = f"oberta_{assig}"
            if estat_clau not in st.session_state:
                st.session_state[estat_clau] = False

            esta_oberta = st.session_state[estat_clau] or bool(cerca)
            simbol = "▾" if esta_oberta else "▸"

            if st.button(f"{simbol}  {assig}", key=f"btn_{assig}", use_container_width=True):
                st.session_state[estat_clau] = not st.session_state[estat_clau]
                st.rerun()

            if esta_oberta:
                apunts_assig = [a for a in filtrats if a.get("Assignatura", "Sense assignatura") == assig]
                temes_assig = sorted(list({a.get("Tema", "Sense tema") for a in apunts_assig}))

                _, col_apartats = st.columns([0.03, 0.97])
                with col_apartats:
                    for tema in temes_assig:
                        apunts_tema = [a for a in apunts_assig if a.get("Tema", "Sense tema") == tema]
                        with st.expander(tema, expanded=bool(cerca)):
                            for i, apunt in enumerate(apunts_tema):
                                data = apunt.get("created_at", "")[:10]
                                st.caption(f"Autor: {apunt.get('Autor', 'Anònim')} | Data: {data}")
                                st.markdown(apunt["Contingut"], unsafe_allow_html=True)
                                if i < len(apunts_tema) - 1:
                                    st.divider()

    # VISTA 2: Assignatura concreta al menú lateral -> Surten directament els desplegables dels apartats
    else:
        titol_seccio = assignatura_elegida
        if tema_elegit != "Tots":
            titol_seccio += f" — {tema_elegit}"
        st.header(titol_seccio)
        st.caption(f"Mostrant {len(filtrats)} bloc(s) d'apunts")

        temes_visibles = sorted(list({item.get("Tema", "Sense tema") for item in filtrats}))

        for tema in temes_visibles:
            apunts_del_tema = [a for a in filtrats if a.get("Tema", "Sense tema") == tema]
            
            with st.expander(tema, expanded=(tema_elegit != "Tots" or bool(cerca))):
                for i, apunt in enumerate(apunts_del_tema):
                    data = apunt.get("created_at", "")[:10]
                    st.caption(f"Autor: {apunt.get('Autor', 'Anònim')} | Data: {data}")
                    st.markdown(apunt["Contingut"], unsafe_allow_html=True)
                    if i < len(apunts_del_tema) - 1:
                        st.divider()
