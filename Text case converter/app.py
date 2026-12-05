
import streamlit as st

st.set_page_config(
    page_title="Text Case Converter",
    page_icon="🔠"
)

st.title("🔠 Text Case Converter")
st.write("Aplikasi Pengubah Format Huruf")

text = st.text_area(
    "Masukkan teks:",
    placeholder="Ketik teks di sini..."
)

case_type = st.selectbox(
    "Pilih format:",
    ["UPPERCASE", "lowercase", "Title Case", "Reverse"]
)

if st.button("Ubah Format"):
    if text:
        if case_type == "UPPERCASE":
            result = text.upper()
        elif case_type == "lowercase":
            result = text.lower()
        elif case_type == "Title Case":
            result = text.title()
        elif case_type == "Reverse":
            result = text[::-1]

        st.subheader("Hasil:")
        st.code(result)
    else:
        st.warning("Masukkan teks terlebih dahulu!")
