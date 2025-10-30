# ML-Deploy-FastAPI-Docker

## Introduction

Déploiement d'un modèle de machine learning avec FastAPI, Docker et AWS
Dans ce démonstrateur, je déploie un modèle de machine learning sous forme d'une API encapsulée
dans une image Docker ensuite poussée sur le cloud (dans une EC2 AWS).
L'apprentissage du modèle n'est pas détaillé ici. Il simule la consommation énergétique d'un procédé de fabrication d'un produit, en fonction des facteurs suivants:


- *type* : classe de produit (variable catégorielle)
- *var_quality*: variable décrivant la qualité du produit 
- *var_process* : variable liée au procédé
- *var_dim1* : variable dimensionnelle 1 du produit
- *var_dim2* : variable dimensionnelle 2 du produit

Le modèle, un pipeline sklearn (columns transformer + lightgbm), est enregistré dans le dossier "data"

La démarche globale de déploiement est illustrée sur la figure ci-dessous:

<img src="images/demarche globale.png" alt="Test API" style="float: left; margin-right: 10px;">

## Prérequis

- Installer [docker](https://www.docker.com/) sur sa machine en local.
  Docker va permettre de créer une image de l'application (fichiers, données, dépendances, etc.), puis de créer des conteneurs de celle-ci qui sont facilement déployables
- Vérifier que docker est installé: docker --version
- Créer un environnement virtuel python (comme pour tout projet applicatif python)
- Installation des packages python dans l'environnement virtuel: fastapi (pour créer le code python de l'API), uvicorn (serveur  web pour python), ainsi que les autres packages nécessaires pour faire tourner l'API.
- Créer les requirements: pip freeze > requirementsapi.txt
- Avoir un compte AWS (possibilité de créer un compte gratuit *Free Tier*)

  
## Créer le fichier python où sera stocké le code de l'API

Ici le code python de l'API est contenu dans le fichier [main.py](main.py)
Il contient le code pour lire le modèle et les méthodes get/post du protocole HTTP.
Ici la prévision du modèle est faite par le décorateur @post("/predict")

## Tester en local l'API

- Lancer l'API avec uvicorn dans un terminal: *uvicorn main:app --reload*  
<img src="images/test_api_local.png" alt="Test API" style="float: left; margin-right: 10px;">

- Puis tester avec requests (dans un jupyter notebook par exemple)

<img src="images/test_api_local_2.png" alt="Test API" style="float: left; margin-right: 10px;">

## Construction de l'image de l'application avec docker

- Création du fichier *Dockerfile* qui va contenir toutes les instructions pour créer une image de l'application
  aller sur le site de hubdocker pour trouver l'image de [python](https://hub.docker.com/_/python)
- Créer un fichier .dockerignore si on veut ignorer certains fichiers dans l'image
- Construire l'image docker. La syntaxe globale est docker build -t <nomimage> . (utiliser des minuscules pour l'image docker)
  Dans notre cas, nous appelons l'image *apiml*: *docker build -t apiml .*
- Lancer l'image docker: *docker run -p 8080:8080 apiml* (les ports sont à adapter à votre cas)
  <img src="images/test_docker_local.png" alt="Test API" style="float: left; margin-right: 10px;">
- Puis tester localement comme précédemment

## Principales commandes docker
- Lister les images docker existantes: docker images
- Forcer la suppression d'une image docker:docker rmi -f <IDimage>
- Lancer l'image docker:docker run -p 8080:8080 <imagename>
- Lister tous les conteneurs créés à partir d’une image donnée: docker ps -a --filter ancestor=imagename
- stopper et supprimer des conteneurs:
  - docker stop <ID_DU_CONTENEUR>
  - docker rm <ID_DU_CONTENEUR>

## Pousser l'image vers docker hub

- Créer un repository sur docker hub (ici nous l'appelons *consumption-forecast*)
 <img src="images/repo_docker_hub.png" alt="Test API" style="float: left; margin-right: 10px;">
 
- taguer l'image: docker tag <nom image locale> <username/nom repository docker hub>
  *docker tag apiml mouquetdavid/consumption-forecast*
 <img src="images/taguer_image_docker.png" alt="Test API" style="float: left; margin-right: 10px;">
 
- pousser l'image vers le repository docker distant. La syntaxe globale est: *docker push <username/nom repository docker hub>* 
  *docker push mouquetdavid/consumption-forecast*
  

## Déployer un conteneur sur un service web

Dans notre cas, nous déployons l'API sur une instance EC2 d'AWS

- Se connecter à AWS
<img src="images/aws_main.png" alt="Test API" style="float: left; margin-right: 10px;"> 

- Aller sur EC2 et créer une instance s'il n'y en a pas et cliquer sur *connecter* pour se connecter à la console de l'instance EC2
<img src="images/aws_ec2.png" alt="Test API" style="float: left; margin-right: 10px;"> 

<img src="images/aws_ec2_console.png" alt="Test API" style="float: left; margin-right: 10px;"> 
- Installer docker (ci-dessous les commandes sur ubuntu)

*sudo apt update*
*sudo apt install docker.io -y*
*sudo systemctl start docker*
*sudo systemctl enable docker*
*sudo usermod -aG docker ubuntu*

- Récupérer l'image sur le docker hub. La synthaxe globale est: *docker pull <username/nom repository docker hub>* 
*docker pull mouquetdavid/consumption-forecast*

- Lancer un conteneur docker
docker run -d -p 8080:8080 --name mon_conteneur image_docker

| option | explication |
|-----------|-----------|
| -d  | détaché (en arrière-plan)  |
| -p 8080:8080 | expose le port 80 du conteneur sur le port 80 de l’instance |
| --name | nom du conteneur |
| image_docker | image Docker (mouquetdavid/consumption-forecast) |

- Tester l'API lancée sur EC2
<img src="images/test_api_ec2.png" alt="Test API" style="float: left; margin-right: 10px;"> 
