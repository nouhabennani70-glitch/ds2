
import API
import donnees

collection = donnees.charger()

while True:
    print ("\n **** GESTION DES PAYS ****")
    print ("1) afficher les pays")
    print ("2) rechercher un pays")
    print ("3) ajouter un pays")
    print ("4) afficher a collection")
    print ("5) compter les pays")
    print ("6) actualiser depuis l'API")
    print("7) quitter")

    choix = input("Choisissez une option : ")
    if choix == "1":
        donnees.afficher()
    elif choix == "2":
        nom = input ("nom du pays : ")
        resultat = donnees.rechercher(nom)
        print(resultat if resultat else "Pays non trouvé")
    elif choix == "3":
        nom = input ("nom du pays : ")
        numero = input ("code du pays : ")
        pays = {"nom": nom, "code": numero}
        donnees.ajouter(pays)
    elif choix == "4":
        collection = donnees.charger()
        print(collection)
    elif choix == "5":
        print("nombre de pays :" , donnees.compter())
    elif choix == "6":
        collection_api = API.recuperer_tt_pays()
        if collection_api:
            for pays in collecton_api:
                donnees.ajouter(pays)
            print("actualisation terminée")
        else:
            print("Erreur lors de la récupération des données depuis l'API")
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Option invalide, veuillez réessayer.")
