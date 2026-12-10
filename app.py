import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Apunts 1r Batxillerat", page_icon="📚", layout="wide")

@st.cache_resource
def iniciar_supabase():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

supabase = iniciar_supabase()

st.title("📚 Apunts 1r Batxillerat")

# Leer apuntes desde Supabase
respuesta = supabase.table("Apunts 1r Batxillerat").select("*").order("created_at", desc=True).execute()
datos = respuesta.data

if not datos:
    st.info("Encara no hi ha apunts pujats. Executa el teu script de Python per publicar el primer.")
else:
    asignaturas = sorted(list({item["Assignatura"] for item in datos if item.get("Assignatura")}))
    
    st.sidebar.header("Filtres")
    asignatura_elegida = st.sidebar.selectbox("Assignatura:", ["Totes"] + asignaturas)
    busqueda = st.sidebar.text_input("Cercar tema o paraula clau:")

    filtrados = datos
    if asignatura_elegida != "Totes":
        filtrados = [a for a in filtrados if a.get("Assignatura") == asignatura_elegida]
    if busqueda:
        b = busqueda.lower()
        filtrados = [
            a for a in filtrados
            if b in a.get("Tema", "").lower() or b in a.get("Contingut", "").lower()
        ]

    st.caption(f"Mostrant {len(filtrados)} apunt(s)")

    for apunte in filtrados:
        with st.container():
            st.subheader(f"{apunte['Tema']} ({apunte['Assignatura']})")
            fecha = apunte.get("created_at", "")[:10]
            st.caption(f"Autor: {apunte.get('Autor', 'Anònim')} | Data: {fecha}")
            st.markdown(apunte["Contingut"], unsafe_allow_html=True)
            st.divider()
