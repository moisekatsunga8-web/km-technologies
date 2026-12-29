KM AI CORE — BACKEND

Présentation

KM AI Core est le moteur central de KM Technologies.

Technologies

- Python
- FastAPI
- Uvicorn
- Pydantic

Structure

backend/
├── application/
│   ├── __init__.py
│   └── main.py
└── requirements.txt

Installation

python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt

Lancement

uvicorn application.main:app --app-dir backend --reload

Vérification

- Accueil : http://127.0.0.1:8000/
- Santé du service : http://127.0.0.1:8000/health
- Documentation API : http://127.0.0.1:8000/docs

État du projet

Socle initial en cours de développement. Le serveur doit encore être lancé et testé.
