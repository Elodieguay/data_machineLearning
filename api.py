from fastapi import FastAPI
from pathlib import Path
import joblib
import pandas as pd
from pydantic import BaseModel, StrictInt
from fastapi import HTTPException
from datetime import date as Date

app = FastAPI(title="Marotte ML API")

model_path = (
    Path(__file__).parent / "models" / "marotte_v2.joblib"
)

artifact = joblib.load(model_path)

model = artifact["model"]
features = artifact["features"]
labels = artifact["labels"]


@app.get("/")
def home():
    return {
        "message": "API Marotte fonctionne",
        "model_version": "v2"
    }

class PredictionRequest(BaseModel):
    features: dict[str, StrictInt]

class Interaction(BaseModel):
    category: str
    interaction_type: str
    date: Date


class EvolutionRequest(BaseModel):
    history: list[Interaction]
    reference_date: Date

@app.post("/predict")
def predict(request: PredictionRequest):

    values = request.features

    if set(values) != set(features):
        raise HTTPException(
            status_code=422,
            detail="Caracteristiques invalides"
        )

    if any(value < 0 for value in values.values()):
        raise HTTPException(
            status_code=422,
            detail="Une interaction ne peut pas etre negative"
        )

    if sum(values.values()) == 0:
        return {
            "model_version": "v2",
            "predicted_interests": []
        }

    X = pd.DataFrame([values], columns=features)

    predictions = model.predict(X)[0]

    interests = []

    for label, prediction in zip(labels, predictions):
        if prediction == 1:
            interests.append(
                label.removeprefix("interet_")
            )

    return {
        "model_version": "v2",
        "predicted_interests": interests
    }


@app.post("/predict/evolution")
def predict_evolution(data: EvolutionRequest):
    # Definir la période des 3 derniers mois
    date_fin = pd.Timestamp(data.reference_date)
    date_debut = date_fin - pd.DateOffset(months=3)

    # Initialiser les features avec des valeurs nulles
    values= {}
    for feature in features:
        values[feature] = 0

    # Parcourir l'historique et compter les interactions pour chaque catégorie
    for interaction in data.history:
        date_interaction = pd.Timestamp(interaction.date)
        if interaction.interaction_type == "like":
            feature = "likes_" + interaction.category

        elif interaction.interaction_type == "participation":
            feature = "participations_" + interaction.category

        else:
            raise HTTPException(
                status_code=422,
                detail="Type d'interaction invalide"
            )

        if feature not in values:
            raise HTTPException(
                status_code=422,
                detail="Categorie invalide"
            )

        # Compter uniquement les interactions récentes
        if date_debut <= date_interaction < date_fin:
            values[feature] += 1

    # Réutiliser notre fonction de prédiction V2
    result = predict(PredictionRequest(features=values))

    result["prediction_version"] = "v3"
    result["interactions_used"] = sum(values.values())

    return result