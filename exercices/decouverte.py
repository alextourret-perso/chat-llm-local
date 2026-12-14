import streamlit as st
print("script executé")

st.title("Découverte")

if "compteur" not in st.session_state:
    st.session_state.compteur = 0

if st.button("Ajouter 1"):
    st.session_state.compteur += 1

st.write(st.session_state.compteur)

