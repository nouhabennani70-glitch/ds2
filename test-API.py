import requests
url = "https://countries.dev/alpha/TN"
reponse = requests.get(url, timeout=10)
print("code :", reponse.status_code)
pays = reponse.json()

print("Nom :", pays["name"])
print("Capitale :", pays["capital"])
print("Population :", pays["population"])
print("region :", pays["region"])