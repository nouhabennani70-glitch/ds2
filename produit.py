
import API
import donnees

collection = donnees.charger()

while True:
    print (" **** GESTION DES PAYS ****")
    print ("1) afficher les pays")
    print ("2) rechercher un pays")
    print ("3) ajouter un pays")
    print("4) quitter")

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
        print("Au revoir !")
        break
    else:
        print("Option invalide, veuillez réessayer.")
