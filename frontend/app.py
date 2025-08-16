import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Login / Signup", page_icon="🔑", layout="centered")

st.title("🔑 Authentication System")

choice = st.radio("Select Action", ["Login", "Signup"])

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if choice == "Signup":
    if st.button("Signup"):
        res = requests.post(f"{API_URL}/signup", json={"username": username, "password": password})
        if res.status_code == 200:
            st.success("✅ Signup successful. You can now log in.")
        else:
            st.error(res.json()["detail"])

elif choice == "Login":
    if st.button("Login"):
        res = requests.post(f"{API_URL}/login", json={"username": username, "password": password})
        if res.status_code == 200:
            st.success("✅ Login successful!")
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
        else:
            st.error(res.json()["detail"])

if st.session_state.get("logged_in"):
    st.subheader(f"Welcome, {st.session_state['username']} 👋")
    if st.button("Logout"):
        st.session_state.clear()
        st.success("Logged out successfully")
