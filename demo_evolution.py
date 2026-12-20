import streamlit as st
import pandas as pd
import requests

st.title("Marotte - Evolution des centres d'intérêt")

df_interactions = pd.read_csv("data/raw/interactions_v2.csv")
df_activities = pd.read_csv("data/raw/activities.csv")
df_predictions = pd.read_csv("data/processed/predictions_v2.csv")

categories = [
    "Creativite",
    "Sport",
    "Nature",
    "Culture",
    "Bien-etre"
]

# On sélectionne les interactions de l'utilisateur
user_id = st.selectbox(
    "Sélectionner un utilisateur",
    df_predictions["user_id"].tolist()
)

df_history = df_interactions[
    df_interactions["user_id"] == user_id
]

df_history = df_history.merge(
    df_activities[["activity_id", "category"]],
    on="activity_id"
)

history = df_history[
    ["category", "interaction_type", "date"]
].to_dict(orient="records")

st.subheader("Historique des interactions")

st.dataframe(df_history)


#On simule de nouvelles interactions en janvier et fevrier 2027
st.subheader("Simuler de nouveaux centres d'intérêt")

category = st.selectbox("Catégorie", categories)

likes = st.slider("Nombre de likes", 0, 5, 5)

participations = st.slider(
    "Nombre de participations", 0, 5, 3
)

new_interactions = []

for i in range(likes):
    new_interactions.append({
        "category": category,
        "interaction_type": "like",
        "date": "2026-12-15"
    })

for i in range(participations):
    new_interactions.append({
        "category": category,
        "interaction_type": "participation",
        "date": "2027-12-20"
    })

# On appelle fatsAPI pour prédire les centres d'intérêt avec l'historique et les nouvelles interactions
def predict_evolution(history, reference_date):

    response = requests.post(
        "http://127.0.0.1:8000/predict/evolution",
        json={
            "history": history,
            "reference_date": reference_date
        },
        timeout=5
    )

    response.raise_for_status()

    return response.json()

#On affiche les résultats de la prédiction
if st.button("Comparer les prédictions"):

    initial = predict_evolution(
        history,
        "2026-12-01"
    )

    updated = predict_evolution(
        history + new_interactions,
        "2027-01-01"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Avant")
        st.write(initial["predicted_interests"])
        st.write("Interactions :", initial["interactions_used"])

    with col2:
        st.subheader("Après")
        st.write(updated["predicted_interests"])
        st.write("Interactions :", updated["interactions_used"])