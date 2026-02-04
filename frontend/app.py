import streamlit as st
import requests
import pandas as pd
import plotly.express as px


API_URL = "http://127.0.0.1:8000"

if "page" not in st.session_state:
    st.session_state.page = "Login"

if "username" not in st.session_state:
    st.session_state.username = None


def navbar():
    col1, col2, col3, col4, col5= st.columns([1,1,1,1,1])
    with col1:
        if st.button("Home"):
            st.session_state.page = "Home"
    with col2:
        if st.button("Markets"):
            st.session_state.page = "Markets"
    with col3:
        if st.button("Buy"):
            st.session_state.page = "Buy"
    with col4:
        if st.button("Portfolio"):
            st.session_state.page = "Portfolio"
    with col5:
        if st.button("Logout"):
            st.session_state.page = "Login"
            st.session_state.username = None

def login_or_register(username, password):
    try:
        r = requests.post(f"{API_URL}/login_or_register", params={"username": username, "password": password})
        if r.status_code == 200:
            st.session_state.username = username
            st.session_state.page = "Home"
        else:
            st.error(r.json().get("detail","Login failed"))
    except requests.exceptions.RequestException:
        st.error("Cannot connect to backend. Is it running?")

def get_prices():
    try:
        r = requests.get(f"{API_URL}/prices")
        if r.status_code == 200:
            return r.json()
        else:
            st.error("Error fetching prices")
            return {}
    except requests.exceptions.RequestException:
        st.error("Cannot connect to backend. Is it running?")
        return {}


def login_page():
    st.title("Login / Register")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login / Register"):
        login_or_register(username, password)

def home_page():
    navbar()
    st.markdown("<h1 style='text-align: center; font-size: 50px;'>WELCOME TO CRYPTO MARKET</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 40px; margin-top:50px;'>START TRADING</h2>", unsafe_allow_html=True)
    if st.button("START TRADING"):
        st.session_state.page = "Markets"

def markets_page():
    navbar()
    st.title("Markets")
    prices = get_prices()
    if not prices:
        return

    for coin, price in prices.items():
        st.subheader(f"{coin} Price in EUR: {price}")

        df = pd.DataFrame({
            "Time": pd.date_range(end=pd.Timestamp.now(), periods=10, freq="D"),
            "Price": [price*(0.95 + 0.01*i) for i in range(10)]
        })
        fig = px.line(df, x="Time", y="Price", title=f"{coin} Chart", labels={"Price":"EUR"})
        st.plotly_chart(fig, use_container_width=True)

def buy_page():
    navbar()
    st.title("Buy Crypto")
    st.write("Ovdje možeš dodati funkcionalnost kupovine coina.")

def portfolio_page():
    navbar()
    st.title("Portfolio")
    st.write("Ovdje možeš dodati funkcionalnost pregleda vaseg portfolia.")

if st.session_state.page == "Login":
    login_page()
elif st.session_state.page == "Home":
    home_page()
elif st.session_state.page == "Markets":
    markets_page()
elif st.session_state.page == "Buy":
    buy_page()
elif st.session_state.page == "Portfolio":
    portfolio_page()
