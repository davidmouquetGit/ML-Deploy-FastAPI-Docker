# ML-Deploy-FastAPI-Docker
Déploiement d'un modèle de machine learning avec FastAIPI, Docker et AWS


## installation de Docker

- Vérifier que docker est installé: docker --version
- Lister les conteneurs en cours d’exécution: docker ps

## Créer un environnement virtuel et l'activer

source /home/davidmouquet/Bureau/ML-Deploy-FastAPI-Docker/env/bin/activate && deactivate

## Installation des librairies python

- pip install fastapi uvicorn

## Créer le fichier python ou sera stocké le code de l'API (main.py par ex)

- Lancer l API avec uvicorn: uvicorn main:app --reload
- Créer les requirements: pip freeze > requirements.txt


## Création du Dockerfile

- aller sur le site de hubdocker pour trouver l'image de python:https://hub.docker.com/_/python
- créer un fichier .dockerignore si on veut ignorer certains fichiers dans l'image
- Construire l'image docker: docker build -t mlfastapi . (utiliser des minuscules pour l'image docker)

## Principales commandes docker
- Lister les images docker existantes: docker image
- Forcer la suppression d'une image docker:docker rmi -f <IDimage>
- Lancer l'image docker:docker run -p 8080:8080 mlfastapi
- Lister tous les conteneurs créés à partir d’une image donnée: docker ps -a --filter ancestor=<nom_image>
- stoper et supprimer des conteneurs:
  - docker stop <ID_DU_CONTENEUR>
  - docker rm <ID_DU_CONTENEUR>
  
## Comment faire lorsque l'on modifie le code de l'api?
- création du fichier docker-compose.yaml

    volumes:
      - ./app

- On relance la construction du conteneur : docker compose up --build
