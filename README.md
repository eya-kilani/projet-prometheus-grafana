# Projet DevOps – Supervision d'une application FastAPI avec Prometheus et Grafana

## 1. Présentation des technologies
- **FastAPI** : Framework Python moderne et rapide pour créer des API REST. L'application est instrumentée via `prometheus-fastapi-instrumentator` afin d'exposer ses métriques au format Prometheus sur `/metrics`.
- **Prometheus** : Système de supervision open-source basé sur une base de données temporelle (TSDB). Il collecte (*scrape*) périodiquement les métriques HTTP (nombre de requêtes, latence, codes de statut) exposées par FastAPI.
- **Grafana** : Plateforme de visualisation permettant de créer des tableaux de bord interactifs à partir des données collectées par Prometheus (requêtes PromQL).

## 2. Architecture du projet
```text
projet-prometheus-grafana/
├── app/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── grafana/
│   └── provisioning/
│       └── datasources/
│           └── datasource.yml
├── prometheus/
│   └── prometheus.yml
├── docker-compose.yml
└── README.md
```

## 3. Lancement de la solution
Assurez-vous que **Docker Desktop** est démarré, puis exécutez :

```bash
cd projet-prometheus-grafana
docker compose up -d --build
```

### Accès aux services
- **FastAPI (Swagger UI)** : http://localhost:8000/docs
- **Métriques FastAPI** : http://localhost:8000/metrics
- **Prometheus** : http://localhost:9090 (vérifier `Status > Targets` que `fastapi-app` est `UP`)
- **Grafana** : http://localhost:3000 (identifiants : `admin` / `admin`)

## 4. Scénario de test (pour vos captures d'écran)
1. **Générer du trafic normal, lent et en erreur** :
   ```powershell
   1..20 | ForEach-Object { curl.exe -s http://localhost:8000/items > $null }
   1..5  | ForEach-Object { curl.exe -s http://localhost:8000/slow > $null }
   1..5  | ForEach-Object { curl.exe -s http://localhost:8000/error > $null }
   ```
2. **Requêtes PromQL utiles dans Grafana** :
   - **Taux de requêtes par seconde (RPS)** :
     `rate(http_requests_total[1m])`
   - **Latence P95 (en secondes)** :
     `histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[1m])) by (le))`
   - **Erreurs HTTP 5xx** :
     `sum(rate(http_requests_total{status=~"5.."}[1m]))`
