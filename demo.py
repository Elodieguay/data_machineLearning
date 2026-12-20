import streamlit as st
import pandas as pd
import requests

st.title("Marotte - Prediction des centres d'interet")

st.caption("Demonstration V2 - Donnees synthetiques")

# Charger les donnees
df = pd.read_csv("data/processed/dataset_v2.csv")

categories = [
    "Creativite",
    "Sport",
    "Nature",
    "Culture",
    "Bien-etre"
]

label_columns = [
    "interet_" + category
    for category in categories
]

# Selectionner les utilisateurs sans preference declaree
df_users = df[
    df[label_columns].isna().all(axis=1)
]

# Selection d'un utilisateur
user_id = st.selectbox(
    "Choisir un utilisateur",
    df_users["user_id"].tolist()
)

user = df_users[
    df_users["user_id"] == user_id
].iloc[0]

# Construire les caracteristiques et le tableau
features = {}
interactions = []

for category in categories:

    likes = int(user["likes_" + category])

    participations = int(
        user["participations_" + category]
    )

    features["likes_" + category] = likes
    features["participations_" + category] = participations

    interactions.append({
        "Categorie": category,
        "Likes": likes,
        "Participations": participations
    })

st.subheader("Historique des interactions")

st.dataframe(
    pd.DataFrame(interactions),
    hide_index=True
)

# Appeler notre API
if st.button("Predire les centres d'interet"):

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={"features": features},
            timeout=5
        )

        response.raise_for_status()

        result = response.json()

        st.subheader("Centres d'interet predits")

        interests = result["predicted_interests"]

        if interests:
            for interest in interests:
                st.success(interest)
        else:
            st.info("Aucun centre d'interet predit")

        st.subheader("Reponse de l'API")

        st.json(result)

    except requests.exceptions.RequestException:
        st.error("Impossible de communiquer avec l'API")