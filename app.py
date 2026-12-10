from supabase import create_client

URL = "https://tumosnbwlrvavrvxralw.supabase.co"
KEY = "sb_publishable_j-InO2PdBoxV2zDW_EyW-g_cUWwc-S7"
supabase = create_client(URL, KEY)

nou_apunt = {
    "Assignatura": "Física",
    "Tema": "Tema 1: Cinemàtica",
    "Autor": "El teu nom",
    "Contingut": """
    ### Equacions principals
    La velocitat en el MRUA es calcula com:
    $$v = v_0 + a \\cdot t$$
    """
}

supabase.table("Apunts 1r Batxillerat").insert(nou_apunt).execute()
print("Apunts pujat correctament!")
