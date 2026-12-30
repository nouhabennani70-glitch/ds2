Projet EXPLORATEUR DU MONDE 

    1. Présentation du projet
L'objectif est de développer une application Python permettant de :
>afficher tout les pays disponibles 
>rechercher un pays précis
>ajouter un pays en entrant son nom
>code et capitale et quitter
ce programme enregistre les informations des pays à partir d'une API.

Les informations disponibles pour chaque pays sont :
- Nom du pays
- Code du pays
- Capitale
- Région
- Population
- Superficie
- Drapeau

      2. API utilisée
Après une recherche sur internet on a trouvé 3 sites qu'on doit utuliser mais on a finit par s'installer avec l'API suivant vue qu'il est gratuit et sans clé

Le nom de l'API "Countries.dev".

URL de l'API : https://countries.dev

Cette API permet de récupérer les informations des pays au format JSON.

Le programme utilise la bibliothèque "requests" pour envoyer des requêtes HTTP à l'API et récupérer les données.

    3.l'équipe:
Projet réalisé par :

- [Nouha Bennani] :donnees.py
- [Ella Oueslati] :API.py
- [Assil Barboura] :produit.py

     
       4. Organisation des fichiers

Le projet est organisé de la manière suivante :


ds2-master/
- API.py          # Communication avec l'API Countries.dev
- donnees.py      # Chargement, sauvegarde et gestion des pays
- produit.py      # Programme principal et menu
- pays.json       # Fichier de stockage des pays
- test-API.py     # Tests de communication avec l'API
- README.md       # Documentation du projet


   
  
Établissement : ISSAT Mahdia

Année universitaire : 2026-2027
