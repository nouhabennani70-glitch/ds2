import requests
from urllib.parse import quote

URL_BASE = "https://countries.dev"

CHAMPS = "name,alpha2Code,capital,region,population,area,flag"

def normalizer_pays(pays):
    """
    Organizer les informations d'un pays dans un dictionnaire avec nos propres clés.
    """

    return {
        "nom": pays.get("name", "Inconnu"),
        "code": pays.get("alpha2Code", ""),
        "capitale": pays.get("capital", "Inconnu"),
        "region": pays.get("region", "Inconnu"),
        "population": pays.get("population", 0),
        "superficie": pays.get("area", 0),
        "drapeau": pays.get("flag", "")
        }

def recuperer_tt_pays():
    """
    Récupérer la liste de tous les pays depuis l'API.
    """

    url = URL_BASE + "/countries"

    response = requests.get(url, params={"fields": CHAMPS}, timeout=15)

    response.raise_for_status()

    try:
        donnees = response.json()
    except ValueError:
        raise ValueError("La réponse de l'API n'est pas un JSON valide.")

    if not isinstance(donnees, list):
        raise ValueError("La réponse de l'API n'est pas une liste .")

    liste_pays = []

    for element in donnees:
        liste_pays.append(normalizer_pays(element))

    return liste_pays

def rechercher_pays_api(nom):
    nom = nom.strip()

    if nom == "":
        return []

    nom_encode = quote(nom, safe="")
    url = URL_BASE + "/name/" + nom_encode

    response = requests.get(url, params={"fields": CHAMPS}, timeout=15)

    if response.status_code == 404:
        return []

    try:
        donnees = response.json()
    except ValueError:
        raise ValueError("La réponse de l'API n'est pas un JSON valide.")

    if isinstance(donnees, dict):
        donnees = [donnees]

    if not isinstance(donnees, list):
        raise ValueError("La réponse de l'API est incorrecte.")

    resultats = []

    for element in donnees:
        resultats.append(normalizer_pays(element))

    return resultats