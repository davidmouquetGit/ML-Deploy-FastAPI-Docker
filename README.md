# ML-Deploy-FastAPI-Docker

## Introduction

Déploiement d'un modèle de machine learning avec FastAIPI, Docker et AWS
Dans ce démonstrateur, je déploie un modèle de machine learning sous forme d'une API encapsulée
dans une image docker qui est ensuite poussée sur le cloud (dans une EC2 AWS).
L'apprentissage du modèle n'est pas détaillée ici. Il simule la consommation énergétique d'un procédé de fabrication d'un produit, en fonction des facteurs suivants:


- *type : classe de produit (variable catégorielle)
- *var_quality : variable décrivant la qualité du produit 
- *var_process : variable liée au procédé
- *var_dim1 : variable dimensionelle 1 du produit
- *var_dim2 : variable dimensionelle 2 du produit

## Prérequis

- Installer [docker](https://www.docker.com/) sur sa machine en local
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


## Pousser l'image vers docker hub

- Créer un repository sur docker hub
- tager l'image: docker tag <nom image locale> <nom repository docker hub>
- pousser l'image vers le repository distant: docker push <nom repository docker hub>

## Déployer un conteneur sur un service web

http://13.51.36.207:80
