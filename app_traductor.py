import streamlit as st
from deep_translator import GoogleTranslator
from datetime import datetime

st.set_page_config(page_title="Traductor IA - Anderson", page_icon="🌍", layout="wide")

st.markdown("""
    <h1 style='text-align: center; color: #2E86AB;'>🌍 Traductor Inteligente con IA</h1>
    <p style='text-align: center; color: gray;'>Traduce automáticamente a Afrikáans, Español e Inglés</p>
    <hr>
""", unsafe_allow_html=True)

opcion = st.radio("¿Qué quieres traducir?", ["Escribir texto", "Subir archivo TXT"], horizontal=True)

texto_original = ""

if opcion == "Escribir texto":
    texto_original = st.text_area("✍️ Escribe el texto en Neerlandés", height=200, placeholder="Hallo, hoe gaat het met jou?")

elif opcion == "Subir archivo TXT":
    archivo = st.file_uploader("📂 Sube tu archivo TXT", type=["txt"])
    if archivo:
        texto_original = archivo.read().decode("utf-8")
        st.text_area("Texto original", texto_original, height=200)

if st.button("🚀 Traducir") and texto_original:
    with st.spinner("⏳ Traduciendo a los 3 idiomas..."):
        traduccion_af = GoogleTranslator(source='nl', target='af').translate(texto_original)
        traduccion_es = GoogleTranslator(source='nl', target='es').translate(texto_original)
        traduccion_en = GoogleTranslator(source='nl', target='en').translate(texto_original)

    st.success("✅ Traducción completada en 3 idiomas")
    st.markdown("---")

    st.subheader("📝 Texto original (Neerlandés)")
    st.text_area("Original", texto_original, height=150)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("🌍 Afrikáans")
        st.text_area("Afrikáans", traduccion_af, height=150)
    with col2:
        st.subheader("🇪🇸 Español")
        st.text_area("Español", traduccion_es, height=150)
    with col3:
        st.subheader("🇬🇧 Inglés")
        st.text_area("Inglés", traduccion_en, height=150)

    col4, col5, col6 = st.columns(3)
    col4.metric("📝 Palabras originales", len(texto_original.split()))
    col5.metric("🌍 Idiomas traducidos", "3")
    col6.metric("⏰ Fecha", datetime.now().strftime('%Y-%m-%d'))

    st.markdown("---")
    st.subheader("⬇️ Descargar traducciones")
    col7, col8, col9 = st.columns(3)
    with col7:
        st.download_button("📄 Descargar Afrikáans", traduccion_af, "traduccion_afrikaans.txt", "text/plain")
    with col8:
        st.download_button("📄 Descargar Español", traduccion_es, "traduccion_espanol.txt", "text/plain")
    with col9:
        st.download_button("📄 Descargar Inglés", traduccion_en, "traduccion_ingles.txt", "text/plain")

st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Desarrollado por Anderson Ayala | 2026</p>", unsafe_allow_html=True)