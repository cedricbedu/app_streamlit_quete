import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_authenticator import Authenticate
import pandas as pd

# Chargement des utilisateurs depuis le CSV
df_users = pd.read_csv("users.csv")

lesDonneesDesComptes = {"usernames": {}}

for _, row in df_users.iterrows():
    lesDonneesDesComptes["usernames"][row["username"]] = {
        "password": row["password"],
        "email": row["email"],
        "failed_login_attemps": 0,
        "logged_in": False,
        "role": row["role"]
        }

authenticator = Authenticate(
lesDonneesDesComptes,
"cookie name",
"cookie key",
30,
)

authenticator.login()

if st.session_state["authentication_status"]:

    with st.sidebar:
        authenticator.logout("Déconnexion")
        selection = option_menu(
            menu_title=f"Bienvenue {st.session_state.get("username", '')}",
            options=["Accueil", "Photos"],
            icons = ["house", "camera"]
            )

    if selection == "Accueil":
        st.write("Bienvenue sur la page d'accueil !")
        st.image("https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExb3ExbWd5ZWFjNWNqYWpicjByeTNqbWlnanBlb3Mya2dybWozaWpnMCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/NoPNkgzHD8HSK6Nr5l/giphy.gif")

    elif selection == "Photos":
        st.write("Bienvenue sur mon album photo")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.header("A cat")
            st.image("https://static.streamlit.io/examples/cat.jpg")
        with col2:
            st.header("A dog")
            st.image("https://static.streamlit.io/examples/dog.jpg")
        with col3:
            st.header("An owl")
            st.image("https://static.streamlit.io/examples/owl.jpg")

elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")
elif st.session_state["authentication_status"] is None:
    st.warning('Les champs username et mot de passe doivent être remplis')