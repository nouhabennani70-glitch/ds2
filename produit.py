
import API
import donnees
collection = donnees.charger_donnees()


champs = {}
while True:
        print("\n========== GESTION DES PAYS ==========")
        print("1) Afficher les pays")
        print("2) Rechercher un pays")
        print("3) Ajouter un pays")
        print("4) Afficher la collection")
        print("5) Compter les pays")
        print("6) Actualiser depuis l'API")
        print("7) Quitter")
        print("======================================")
        choix = input(": ")
        if choix == "1":
            afficher(champs)
        elif choix == "2":
            nom = input("nom : ")
            print(rechercher(champs, nom))
        elif choix == "3":
            ajouter(champs, nom, numero)
        elif choix == "4":
        elif choix == "5":
        elif choix == "6":
        elif choix == "7":
            print("Au revoir")
        else:
            print("choix inconnu, réessayez.")
