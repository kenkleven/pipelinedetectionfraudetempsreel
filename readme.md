# ML Distribué – Détection de Fraude en Temps Réel
## Description

Ce projet met en place un pipeline ML distribué pour la détection de fraude sur des transactions financières en temps réel. Il utilise :

- Kafka + Zookeeper pour l’ingestion et la diffusion des transactions.

- Spark Structured Streaming pour le traitement et le stockage des données.

- Scikit-learn pour l’entraînement du modèle de classification.

- FastAPI + Gradio pour servir le modèle et tester les prédictions.

- Docker Compose pour orchestrer tous les services facilement.

Le projet est conçu pour fonctionner en local, avec un flux complet de bout en bout : ingestion → traitement → entraînement → prédiction.


---

### 1. Cloner le repo
```bash
ml_distributed/
│
├── docker-compose.yml      # Configuration des services Docker
├── Dockerfile.app          # Dockerfile FastAPI + Gradio
├── Dockerfile.spark        # Dockerfile Spark
├── requirements.txt        # Dépendances Python
├── main.py                 # API FastAPI + interface Gradio
├── producer.py             # Producteur Kafka
├── consumer_spark.py       # Job Spark Structured Streaming
├── train.py                # Entraînement ML
├── creditcard.csv          # Dataset de transactions
└── transactions.db         # Stockage des transactions (créé automatiquement)

```

---

### Prérequis

- Docker et Docker Compose installés.
- Fichier creditcard.csv (dataset Kaggle “Credit Card Fraud Detection”).

---



### Instructions
1️⃣ Lancer les services Docker
```bash
docker-compose up --build
```

2️⃣ Produire des transactions vers Kafka
```bash
docker exec -it pipelinemlops-app-1  bash 
python produceur.py
```

3️⃣ Entraîner le modèle ML
```bash
docker exec -it pipelinemlops-app-1  bash 
python train.py
```

4️⃣ Tester le modèle
- API FastAPI : URL : http://localhost:8000/docs Permet de prédire via JSON { "V1":..., "V2":..., "Amount":..., "Time":..., "Class":... }.

- Gradio : URL : http://localhost:7860 Interface web pour tester des transactions en entrée et voir les prédictions.

---
