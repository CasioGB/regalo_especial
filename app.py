import streamlit as st

st.set_page_config(page_title="Para ti", page_icon="❤️")

st.title("❤️ ¡Hola, mi cachetoncita! ❤️")
st.write("### Eres lo más importante en mi vida.")

if st.button('Haz clic para tu sorpresa'):
    st.balloons()
    st.snow()
    st.success("¡TE AMO MUCHÍSIMO! 😍")
    st.write("Cada globo y cada copo es un beso de mi parte.")
