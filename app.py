import streamlit as st

st.title("Aadhi's AI Outfit Engine")

st.subheader("Your AI stylist is waking up~")

mood = st.selectbox(
    "Choose your vibe:",
    ["Streetwear", "Dark Academia", "Minimal", "Y2K", "Casual","Femme Fatale","Boho Chic","Monochrome","Clean girl"]
)

st.write(f"Today's aesthetic: {mood}")