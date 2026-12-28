# 1. L'outil pour lire les CSV
import csv

# 2. Le chemin du fichier
CHEMIN_ABONNES = "donnees/abonnes.csv"


# 3. Les fonctions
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


def dedoublonner(lignes):
    """Garde la première apparition de chaque abonné."""
    ids_vus = set()
    uniques = []
    for ligne in lignes:
        if ligne["id_abonne"] not in ids_vus:
            ids_vus.add(ligne["id_abonne"])
            uniques.append(ligne)
    return uniques


def calculer_taux(abonnes):
    """Renvoie la part des abonnés résiliés."""
    if not abonnes:
        return 0
    partis = 0
    for abonne in abonnes:
        if abonne["statut"] == "résilié":
            partis += 1
    return partis / len(abonnes)


# 4. On utilise les fonctions
lignes = lire_abonnes(CHEMIN_ABONNES)

total, distincts, doublons = calculer_volume(lignes)
print("Nombre de lignes :", total)
print("Abonnés distincts :", distincts)
print("Lignes en double :", doublons)

uniques = dedoublonner(lignes)
print(f"Taux de résiliation : {calculer_taux(uniques):.1%}")