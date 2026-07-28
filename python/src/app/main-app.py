import streamlit as st


st.set_page_config(page_title="Accounts Portal", page_icon="👤", layout="wide")

st.title("Accounts Portal")
st.caption("Manage account information from one place.")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Go to", ("Home", "Accounts", "Settings"), label_visibility="collapsed")

if page == "Home":
    st.header("Home")
    st.write("Welcome to the Accounts Portal.")
elif page == "Accounts":
    st.header("Accounts")
    st.write("Account management tools will appear here.")
else:
    st.header("Settings")
    st.write("Application settings will appear here.")
