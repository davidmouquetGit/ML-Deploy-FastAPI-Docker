# ML-Deploy-FastAPI-Docker

## Introduction

Déploiement d'un modèle de machine learning avec FastAIPI, Docker et AWS
Dans ce démonstrateur, je déploie un modèle de machine learning sous forme d'une API encapsulée
dans une image docker qui est ensuite poussée sur le cloud (dans une EC2 AWS).
L'apprentissage du modèle n'est pas détaillée ici. Il simule la consommation énergétique d'un procédé de fabrication d'un produit, en fonction des facteurs suivants:


- *type* : classe de produit (variable catégorielle)
- *var_quality*: variable décrivant la qualité du produit 
- *var_process* : variable liée au procédé
- *var_dim1* : variable dimensionelle 1 du produit
- *var_dim2* : variable dimensionelle 2 du produit

Le modèle, un pipeline sklearn (columns transformer + lightgbm), est enregistré dans le dossier "data"

## Prérequis

- Installer [docker](https://www.docker.com/) sur sa machine en local.
  docker va permettre de créer une image de l'application (fichiers, données, dépendances, etc.) de créer des conteneurs de celle-ci qui sont facilement déployable
  Vérifier que docker est installé: docker --version
- Créer un environnement virtuel python (comme pour tout projet applicatif python)
- Installation des packages python dans l'environnement virtuel: fastapi (pour créer le code python de l'API), uvicorn (serveur  web pour python), ainsi que les autres packages nécessaire pour faire tourner l'API.

## Créer le fichier python où sera stocké le code de l'API

Ici le code python de l'API est contenu dans le fichier [main.py](main.py)
Il contient le code pour lire le modèle et les méthodes get/post du protocole HTTP.
Ici la prévision du modèle est faite par le décorateur @post("/predict")

## Tester en local l'API

- Lancer l'API avec uvicorn dans un terminal: uvicorn main:app --reload  
<img src="images/test_api_local.png" alt="Test API" style="float: left; margin-right: 10px;">

- Puis tester avec requests (dans un jupyter notebook par exemple)

<img src="images/test_api_local_2.png" alt="Test API" style="float: left; margin-right: 10px;">

- Créer les requirements: pip freeze > requirements.txt


## Construction de l'image de l'application avec docker

- Création du fichier *dockerfile* qui va contenir toutes les instructions pour créer une image de l'application
  aller sur le site de hubdocker pour trouver l'image de [python](https://hub.docker.com/_/python)
- créer un fichier .dockerignore si on veut ignorer certains fichiers dans l'image
- Construire l'image docker. la synthaxe globale est docker build -t <nomimage> . (utiliser des minuscules pour l'image docker)
  Dans notre  cas nous appelond limage *apiml*: docker build -t apiml .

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
