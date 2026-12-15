import streamlit as st

st.set_page_config(
    page_title="AgroSathi AI",
    page_icon="🌱",
    layout="centered",
)

st.title("🌱 AgroSathi AI")
st.subheader("Your Smart Agriculture Assistant")
st.write(
    "Welcome! Ask me anything about farming, "
    "crops, fertilizers, irrigation and plant diseases."
)

st.sidebar.header("Farmer Information")

location = st.sidebar.text_input(
    "Your Location",
    placeholder="Example: Jalgaon, Maharashtra",
)

crop = st.sidebar.selectbox(
    "Select Your Crop",
    [
        "Watermelon",
        "Banana",
        "Cotton",
        "Soybean",
        "Onion",
        "Other",
    ],
)

language = st.sidebar.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"],
)

st.header("Ask AgroSathi")

question = st.chat_input("Ask your farming question...")

if question:
    st.chat_message("user").write(question)
    st.chat_message("assistant").write(
        "Welcome to AgroSathi AI! 🌱 "
        "Your question has been received. "
        "We will connect the AI brain in the next step."
    )

st.caption("AgroSathi AI | Smart Farming Assistant")