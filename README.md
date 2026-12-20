# Marotte - Machine Learning

## Contexte

Marotte est un projet de plateforme permettant aux utilisateurs de découvrir des activités de loisirs proposées notamment par des associations.

L'objectif est d'utiliser le Machine Learning pour identifier les centres d'intérêt des utilisateurs à partir de leurs interactions sur la plateforme, afin de leur proposer des activités adaptées à leurs préférences.

## Problématique

Comment le Machine Learning peut-il identifier les centres d'intérêt des utilisateurs de Marotte à partir de leur historique d'interactions, tout en tenant compte de l'évolution de leurs préférences ?

## Données

Marotte étant encore en cours de développement, les données utilisées dans ce projet sont fictives et générées à l'aide de Faker et de Python.

Elles représentent :

- Les utilisateurs et leurs centres d'intérêt déclarés.
- Les activités de loisirs.
- Les interactions des utilisateurs : likes et participations.

Aucune donnée externe n'est utilisée.

## Solutions proposées

Le projet a été développé en trois versions.

### V1 - Classification multiclasses

Prédire le centre d'intérêt dominant d'un utilisateur à partir de son historique d'interactions.

### V2 - Classification multilabel

Prédire plusieurs centres d'intérêt pour un même utilisateur à l'aide de la régression logistique et de MultiOutputClassifier.

### V3 - Évolution des centres d'intérêt

Prendre en compte l'évolution des préférences en utilisant les interactions des trois derniers mois, sans réentraîner le modèle V2.

## Notebooks

Les notebooks Jupyter permettent de suivre les différentes étapes
du projet :

- `01_generation_data.ipynb` : génération des données fictives.
- `02_exploration_data.ipynb` : exploration des données.
- `03_classification_v1.ipynb` : classification multiclasses.
- `04_classification_v2.ipynb` : classification multilabel.
- `05_classification_v3.ipynb` : évolution des prédictions.

Les notebooks sont à exécuter dans l'ordre. FastAPI doit être lancé
après la génération du modèle V2 pour exécuter la V3.

## Lancer le projet

Les commandes suivantes doivent être exécutées depuis la racine
du projet.

Synchronise 
```bash 
uv sync
```
### FastAPI

Lancer l'API :

```bash
uv run uvicorn api:app --reload
```

La documentation Swagger est accessible à l'adresse :

http://localhost:8000/docs

### Streamlit

Dans un second terminal, lancer la démonstration V2 :

```bash
uv run streamlit run demo.py
```

Ou lancer la démonstration V3 :

```bash
uv run streamlit run demo_evolution.py
```

L'interface Streamlit permet de sélectionner un utilisateur,
de simuler de nouvelles interactions et d'observer les prédictions
du modèle.

FastAPI doit rester actif pendant l'utilisation de Streamlit.

## Technologies utilisées

- Python
- Pandas
- Faker
- Scikit-learn
- Jupyter Notebook
- FastAPI
- Streamlit

## Limites du projet

Les résultats reposent sur des données fictives. Ce projet permet de démontrer le fonctionnement du Machine Learning et son intégration dans une application, mais une validation sur des données réelles sera nécessaire pour évaluer la fiabilité des prédictions.