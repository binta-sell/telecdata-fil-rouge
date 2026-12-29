import csv

CHEMIN_ABONNES = "donnees/abonnes.csv"
CHEMIN_OFFRES = "donnees/offres.csv"
CHEMIN_RAPPORT = "rapport_etape1.txt"


def lire_csv(chemin):
    """Lit un fichier CSV et renvoie la liste des lignes."""
    with open(chemin, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def calculer_volume(lignes):
    """Compte les lignes, les abonnés distincts et les doublons."""
    ids = {ligne["id_abonne"] for ligne in lignes}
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


def analyser_offres(abonnes, offres):
    """Nombre d'abonnés et taux par offre, puis taux par type d'offre."""
    resultats = []
    for offre in offres:
        groupe = [a for a in abonnes if a["id_offre"] == offre["id_offre"]]
        resultats.append(f"{offre['nom_offre']} : {len(groupe)} abonnés, {calculer_taux(groupe):.1%}")
    for type_offre in ["prépayé", "forfait"]:
        codes = [o["id_offre"] for o in offres if o["type_offre"] == type_offre]
        groupe = [a for a in abonnes if a["id_offre"] in codes]
        resultats.append(f"Total {type_offre} : {calculer_taux(groupe):.1%}")
    return resultats


def compter_regions(abonnes):
    """Compte chaque libellé de région, tel qu'il est écrit."""
    comptes = {}
    for abonne in abonnes:
        region = abonne["region"]
        comptes[region] = comptes.get(region, 0) + 1
    return comptes


def analyser_ages(abonnes):
    """Compte les âges manquants et aberrants, et fait la moyenne des âges valides."""
    manquants = 0
    aberrants = 0
    valides = []
    for abonne in abonnes:
        texte = abonne["age"].strip()
        if texte == "":
            manquants += 1
            continue
        try:
            age = float(texte)
        except ValueError:
            aberrants += 1
            continue
        if 10 <= age <= 100:
            valides.append(age)
        else:
            aberrants += 1
    moyenne = sum(valides) / len(valides) if valides else 0
    return manquants, aberrants, moyenne


def calculer_prix_moyen(abonnes, offres):
    """Prix mensuel moyen des offres des abonnés actifs."""
    prix = {o["id_offre"]: float(o["prix_mensuel_gnf"]) for o in offres}
    montants = [prix[a["id_offre"]] for a in abonnes
                if a["statut"] == "actif" and a["id_offre"] in prix]
    return sum(montants) / len(montants) if montants else 0


def creer_rapport():
    """Rassemble tous les indicateurs dans un texte."""
    lignes = lire_csv(CHEMIN_ABONNES)
    offres = lire_csv(CHEMIN_OFFRES)
    uniques = dedoublonner(lignes)

    total, distincts, doublons = calculer_volume(lignes)
    rapport = [
        "1. VOLUME",
        f"Nombre de lignes : {total}",
        f"Abonnés distincts : {distincts}",
        f"Lignes en double : {doublons}",
        "",
        "2. RÉSILIATION",
        f"Taux de résiliation : {calculer_taux(uniques):.1%}",
        "",
        "3. OFFRES",
    ]
    rapport += analyser_offres(uniques, offres)

    rapport += ["", "4. RÉGIONS"]
    for region, nombre in sorted(compter_regions(uniques).items()):
        rapport.append(f"'{region}' : {nombre}")

    manquants, aberrants, age_moyen = analyser_ages(uniques)
    rapport += [
        "",
        "5. ÂGE",
        f"Âges manquants : {manquants}",
        f"Âges aberrants : {aberrants}",
        f"Âge moyen : {age_moyen:.1f} ans",
        "",
        "6. REVENU D'ABONNEMENT",
        f"Prix mensuel moyen (actifs) : {calculer_prix_moyen(uniques, offres):.0f} GNF",
    ]
    return "\n".join(rapport)


texte = creer_rapport()
print(texte)
with open(CHEMIN_RAPPORT, "w", encoding="utf-8") as f:
    f.write(texte)
