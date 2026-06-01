from bs4 import BeautifulSoup #importer la bibliothèque pour lire le fichier TEI

filename = "C:/Users/maeva/Downloads/CORNEILLEP_CID.xml" #le nom du fichier TEI

with open(filename, "r", encoding="utf-8") as f: #ouvrir le fichier
    soup = BeautifulSoup(f, "xml")  


personnages_textes = {} #créer un dictionnaire vide pour stocker les personnages

all_sp = soup.find_all("sp") #prendre toutes les balises sp dans une liste

for sp in all_sp: #parcourir la liste des balises sp
    locuteur = sp.get("who") #récupérer le nom du locuteur
    lignes = [l.get_text() for l in sp.find_all("l")] #récupérer tous les vers prononcés
    try : 
        personnages_textes[f"{locuteur}"] += lignes #ajouter les vers au dictionnaire
    except:
        personnages_textes[f"{locuteur}"] = lignes #idem
        

for personnage, repliques in personnages_textes.items(): #parcourir le dictionnaire des personnages/répliques
    texte_complet = "\n".join(repliques)
    with open(f"C:/Users/maeva/Downloads/{personnage}.txt", "w", encoding="utf-8") as f: #enregistrer un fichier de vers par personnage
        f.write(texte_complet)
