FROM python:3.11-slim

# Définir répertoire de travail dans le conteneur

WORKDIR /app

# Installe les dépendances système nécessaires
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    libgomp1

# Copier le fichier requirements.txt

COPY requirementsapi.txt /app

RUN pip install -r requirementsapi.txt

COPY . /app

# Commande pour executer fastapi

CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8080","--reload"]