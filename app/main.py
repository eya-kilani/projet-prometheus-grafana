"""Application FastAPI de référence supervisée par Prometheus et Grafana."""

import asyncio
import random
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(
    title="FastAPI Reference App - DevOps",
    description="Application FastAPI de référence supervisée par Prometheus et Grafana.",
    version="1.0.0",
)

# Instrumentation Prometheus : expose automatiquement /metrics
Instrumentator().instrument(app).expose(app)


class Item(BaseModel):
    """Modèle représentant un article."""

    name: str
    price: float
    in_stock: bool = True


items_db: dict[int, Item] = {
    1: Item(name="Clavier mécanique", price=89.99, in_stock=True),
    2: Item(name="Souris sans fil", price=49.50, in_stock=True),
    3: Item(name="Écran 27 pouces", price=299.00, in_stock=False),
}


@app.get("/")
def read_root():
    """Retourne le message d'accueil de l'API."""
    return {"message": "Bienvenue sur l'application FastAPI supervisée par Prometheus & Grafana"}


@app.get("/health")
def health_check():
    """Vérifie l'état de santé de l'application."""
    return {"status": "ok"}


@app.get("/items")
def list_items():
    """Retourne la liste de tous les articles."""
    return items_db


@app.get("/items/{item_id}")
def get_item(item_id: int):
    """Retourne un article par son identifiant."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return items_db[item_id]


@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    """Ajoute ou met à jour un article."""
    items_db[item_id] = item
    return {"id": item_id, "item": item}


@app.get("/slow")
async def slow_endpoint():
    """Simule une latence aléatoire pour observer les courbes de temps de réponse dans Grafana."""
    delay = random.uniform(0.3, 1.5)
    await asyncio.sleep(delay)
    return {"message": "Réponse lente simulée", "delay_seconds": round(delay, 3)}


@app.get("/error")
def error_endpoint():
    """Simule une erreur serveur HTTP 500 pour tester la détection d'erreurs."""
    raise HTTPException(status_code=500, detail="Erreur interne simulée pour test Prometheus")
