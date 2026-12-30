import json

FICHIER = "pays.json"

def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("  Fichier de donnees abime : on repart d'une liste vide.")
        return []


def sauvegarder(pays):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(pays, f, ensure_ascii=False, indent=2)

def ajouter(element):
    elements = charger()
    if not element.get("code"):
        print("Erreur : code du pays manquant.")
        return
        
    for pays in elements:
        if pays.get("code", "").lower() == element["code"].lower():
            print("Ce pays existe déjà.")
            return

    elements.append(element)

    if sauvegarder(elements):
        print("Pays ajouté avec succès.")
    sauvegarder(elements)

def rechercher(nom):
    elements = charger()
    for element in elements:
        if element.get("nom", "").lower() == nom.lower(): 
            return element
    return None


def afficher():
    elements = charger()
    for element in elements:
        print("Nom :", element["nom"])
        print("code :", element["code"])
        print("Capitale :", element["capitale"])
        print("region :", element["region"])
        print("Population :", element["population"])
        print("superficie :", element["superficie"])
        print("drapeau :", element["drapeau"])
        print("----------")
