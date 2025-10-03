FROM python:3.11-slim

# Définir répertoire de travail dans le conteneur

WORKDIR /app

# Copier le fichier requirements.txt

COPY requirements.txt /app

RUN pip install -r requirements.txt

COPY . /app

# Commande pour executer fastapi

CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8080","--reload"]