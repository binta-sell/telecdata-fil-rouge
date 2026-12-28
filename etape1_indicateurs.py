import csv

CHEMIN_ABONNES = "donnees/abonnes.csv"


def lire_abonnes(chemin):
    """Lit le fichier CSV et renvoie la liste des lignes."""
    with open(chemin, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def calculer_volume(lignes):
    """Compte les lignes, les abonnés distincts et les doublons."""
    ids = set()
    for ligne in lignes:
        ids.add(ligne["id_abonne"])
    return len(lignes), len(ids), len(lignes) - len(ids)


lignes = lire_abonnes(CHEMIN_ABONNES)
total, distincts, doublons = calculer_volume(lignes)
print("Nombre de lignes :", total)
print("Abonnés distincts :", distincts)
print("Lignes en double :", doublons)