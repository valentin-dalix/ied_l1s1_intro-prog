def ouvrir_fichier():

    contenu_csv = []
    fichier = input("Nom du fichier : ")

    try:
        with open (fichier, "r") as f:
            for ligne in f:
                contenu_csv.append(ligne.strip())
    except FileNotFoundError:
        print("Ce fichier n'existe pas")
    else:
        print("Lecture réussie")
        normaliser_donnees(contenu_csv)

def normaliser_donnees(contenu_csv):

def extraire_donnees():
    liste_mesures = []
    compteur = 0

    for ligne in contenu_csv:
        if compteur == 0:
            compteur += 1
        else:
            extraction = ligne.split(";")
            salle = extraction[0]
            jour = extraction[1]
            heure = int(extraction[2])
            consommation = float(extraction[3])
            temperature = float(extraction[4])
            mesure = {"salle": salle, "jour": jour, "heure": heure, "consommation": consommation, "temperature": temperature}
            liste_mesures.append(mesure)


ouverture_fichier()
# menu()












# sans les () pour le moment

# def afficher_salles
# def rechercher_salle
# def diagnostic
# def calculer_statistiques
# def detecter_anomalies
# def sauvegarder_donnees
# def menu