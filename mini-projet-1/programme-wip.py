def ouvrir_fichier():

    while True:
        fichier = input("Nom du fichier : ")
        try:
            with open (fichier, "r") as f:
                print("Lecture réussie...")
                liste_mesures, nombre_salles = normaliser_donnees(f)
                return liste_mesures, nombre_salles
        except FileNotFoundError:
            print("Ce fichier n'existe pas")


def normaliser_donnees(f):
    
    print("Normalisation des données...")
    
    contenu_csv = []
    lignes_lues = 0
    lignes_corrigees = 0
    lignes_ignorees = 0
    nombre_salles = set()
    compteur = 1

    for ligne in f:
        contenu_csv.append(ligne.strip())

    donnees_exploitables = contenu_csv[1:]

    lignes_lues += len(donnees_exploitables)

    liste_mesures = []

    for ligne in donnees_exploitables:
        compteur += 1
        correction = False
        extraction = ligne.split(";")
        if len(extraction) == 5:
            try:
                salle = extraction[0].upper().strip(" ")
                if extraction[0] != salle:
                    correction = True
                jour = extraction[1]
                heure = int(extraction[2])
                if not 0 <= heure <= 23:
                    print(f"ligne {compteur} ignorée : heure incorrecte détectée.")
                    lignes_ignorees += 1
                    continue
                consommation = float(extraction[3])
                if consommation <= 0:
                    print(f"Ligne {compteur} ignorée : consommation incorrecte détectée.")
                    lignes_ignorees += 1
                    continue
                temperature = float(extraction[4])
                if correction == True:
                    print(f"Ligne {compteur} corrigée : \"{extraction[0]}\" devient \"{salle}\".")
                    lignes_corrigees += 1
            except ValueError:
                print(f"Ligne {compteur} ignorée : valeur incorrecte détectée.")
                lignes_ignorees += 1
                continue
        else:
            print(f"Ligne {compteur} ignorée : champ manquant.")
            lignes_ignorees += 1
            continue

        mesure = {"salle": salle, "jour": jour, "heure": heure, "consommation": consommation, "temperature": temperature}
        liste_mesures.append(mesure)
    
    for mesure in liste_mesures:
        nombre_salles.add(mesure["salle"])

    print("\n===== CONTROLE DES DONNEES =====\n")
    print("Nombre de lignes lues :", lignes_lues)
    print("Nombre de lignes valides (dont corrigées) :", (lignes_lues - lignes_ignorees))
    print("Nombre de lignes corrigees :", lignes_corrigees)
    print("Nombre de lignes ignorees :", lignes_ignorees)
    print("Nombre de salles detectees :", len(nombre_salles))

    return liste_mesures, nombre_salles


def afficher_mesures(liste_mesures):

    print("----- Mesures détectées -----")
    for mesure in liste_mesures:
        print(mesure)


def afficher_salles(nombre_salles):

    print(f"----- {len(nombre_salles)} salle(s) détectées -----")
    print(nombre_salles)


# def rechercher_salle():

def afficher_menu():

    print("\n===== DONNEES ENERGETIQUES =====\n")
    print("1. Afficher les mesures")
    print("2. Afficher les salles")
    print("3. Rechercher une salle")
    print("4. Afficher les statistiques")
    print("5. Rechercher les anomalies")
    print("6. Sauvegarder les données nettoyees")
    print("7. Afficher le menu")
    print("8. Quitter")


def menu(liste_mesures, nombre_salles):

    afficher_menu()
    while True:
        try:
            choix = int(input("\nVotre choix (7 pour afficher le menu à nouveau) : "))
        except ValueError:
            print("Choix incorrect, choisir un chiffre entre 1 et 8.")
            continue
        if choix == 1:
            print()
            afficher_mesures(liste_mesures)
        elif choix == 2:
            print()
            afficher_salles(nombre_salles)
        elif choix == 3:
            print("En cours de développement...")
        elif choix == 4:
            print("En cours de développement...")
        elif choix == 5:
            print("En cours de développement...")
        elif choix == 6:
            print("En cours de développement...")
        elif choix == 7:
            afficher_menu()
        elif choix == 8:
            break
        else:
            print("Choix incorrect, choisir un chiffre entre 1 et 8.")



liste_mesures, nombre_salles = ouvrir_fichier()
menu(liste_mesures, nombre_salles)





# def calculer_statistiques
# def detecter_anomalies
# def sauvegarder_donnees