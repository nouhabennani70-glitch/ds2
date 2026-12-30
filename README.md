Projet EXPLORATEUR DU MONDE 

    1. Présentation du projet
L'objectif est de développer une application Python permettant de afficher tout les pays disponibles, rechercher un pays précis, ajouter un pays en entrant son nom, code et capitale et quitter. ce programme enregistre les informations des pays à partir d'une API.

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

     3. Fonctionnalités du programme
Notre application propose les fonctionnalités suivantes :

1. Afficher les pays : afficher les pays enregistrés dans le fichier JSON.
2. Rechercher un pays(en anglais) : rechercher un pays à partir de son nom.
3. Ajouter un pays : ajouter un pays à la collection enregistrée.
4. Quitter : fermer le programme.

Les données sont enregistrées dans un fichier "pays.json" afin de pouvoir être réutilisées lors des prochaines exécutions.

    4. Organisation des fichiers

Le projet est organisé de la manière suivante :


ds2-master/

 
- API.py          # Communication avec l'API Countries.dev
- donnees.py      # Chargement, sauvegarde et gestion des pays
- produit.py      # Programme principal et menu
- pays.json       # Fichier de stockage des pays
- test-API.py     # Tests de communication avec l'API
- README.md       # Documentation du projet



      5. Bibliothèques nécessaires

Le projet utilise les bibliothèques suivantes :

- "requests" : pour communiquer avec l'API.                             
- "json" : pour lire et enregistrer les données au format JSON.
- "urllib.parse" : pour encoder le nom du pays dans l'URL.

La bibliothèque "json" et le module "urllib.parse" sont intégrés à Python.
Il n'est donc pas nécessaire de les installer mais on a vérifier d'après cette commande au terminale

```
pip show requests
```

    6. Installation et exécution du programme

 Étape 1 : Télécharger le projet

Télécharger ou cloner le dépôt GitHub du projet.

 Étape 2 : Installer la bibliothèque nécessaire

Ouvrir le terminal dans le dossier du projet et exécuter :

```
pip install requests
```

 Étape 3 : Lancer le programme

Exécuter la commande suivante :

```
python produit.py
```

Le menu principal s'affiche et permet à l'utilisateur de choisir une fonctionnalité.



    7-l'équipe:
Projet réalisé par :

- [Nouha Bennani] :donnees.py
- [Ella Oueslati] :API.py
- [Assil Barboura] :produit.py

Établissement : ISSAT Mahdia

Année universitaire : 2026-2027
