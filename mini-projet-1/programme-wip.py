def ouvrir_fichier():

    while True:
        fichier = input("Nom du fichier : ")
        try:
            with open (fichier, "r") as f:
                print("Lecture réussie...")
                liste_mesures, salles = normaliser_donnees(f)
                return liste_mesures, salles
        except FileNotFoundError:
            print("Ce fichier n'existe pas")


def normaliser_donnees(f):
    """Supprime l'en-tête + extrait les données + ignore ou corrige les erreurs"""

    print("Normalisation des données...")

    contenu_csv = []
    lignes_lues = 0
    lignes_corrigees = 0
    lignes_ignorees = 0
    salles = set()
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
        salles.add(mesure["salle"])

    print("\n===== CONTROLE DES DONNEES =====\n")
    print("Nombre de lignes lues :", lignes_lues)
    print("Nombre de lignes valides (dont corrigées) :", (lignes_lues - lignes_ignorees))
    print("Nombre de lignes corrigees :", lignes_corrigees)
    print("Nombre de lignes ignorees :", lignes_ignorees)
    print("Nombre de salles detectees :", len(salles))

    return liste_mesures, salles


def afficher_mesures(liste_mesures):

    print("----- Mesures détectées -----")
    compteur = 1
    for mesure in liste_mesures:
        print(f"{compteur} / Salle {mesure["salle"]}, {mesure["jour"].lower()} à {mesure["heure"]} heures | conso. = {mesure["consommation"]} kWh / temp. = {mesure["temperature"]} °C")
        compteur += 1


def afficher_salles(salles):

    print(f"----- {len(salles)} salle(s) détectées -----")
    for salle in salles:
        print(salle)


def rechercher_salle(liste_mesures):
    
    existe = False
    
    recherche = input("Nom de la salle à afficher :").strip().upper()
    for mesure in liste_mesures:
        if recherche == mesure["salle"]:
            print(f"Salle {mesure["salle"]}, {mesure["jour"].lower()} à {mesure["heure"]} heures | conso. = {mesure["consommation"]} kWh / temp. = {mesure["temperature"]} °C")
            existe = True
    if existe == False:
        print("Cette salle n'existe pas.")


def afficher_statistiques(liste_mesures):

    existe = False
    consommation_salle = []
    temperature_salle = []
    nombre_mesure_salle = 0

    recherche = input("Nom de la salle à afficher :").strip().upper()
    for mesure in liste_mesures:
        if recherche == mesure["salle"]:
            consommation_salle.append(mesure["consommation"])
            temperature_salle.append(mesure["temperature"])
            nombre_mesure_salle += 1
            existe = True
    if existe == False:
        print("Cette salle n'existe pas.")
        return
        
    print(f"----- Statistiques pour la salle {recherche} -----")
    print(f"Nombre de mesures : {nombre_mesure_salle}")
    print(f"Consommation moyenne : {sum(consommation_salle) / nombre_mesure_salle:.2f} kWh")
    print(f"Consommation minimale : {min(consommation_salle):.2f} kWh")
    print(f"Consommation maximale : {max(consommation_salle):.2f} kWh")
    print(f"Température moyenne : {sum(temperature_salle) / nombre_mesure_salle:.2f} °C")

def rechercher_anomalies(liste_mesures, salles, coefficient=1.3):

    nombre_anomalies = 0
    print(f"----- Anomalies (seuil : {coefficient} x moyenne de référence) -----")

    for salle in salles:
        mesures_salle = []
        for mesure in liste_mesures:
            if mesure["salle"] == salle:
                mesures_salle.append(mesure)

        n = len(mesures_salle)
        if n < 2:
            continue

        total = 0
        for mesure in mesures_salle:
            total += mesure["consommation"]

        for mesure in mesures_salle:
            reference = (total - mesure["consommation"]) / (n - 1)
            seuil = coefficient * reference
            if mesure["consommation"] > seuil:
                nombre_anomalies += 1
                print(f"Salle {mesure['salle']}, {mesure['jour'].lower()} à {mesure['heure']} heures")
                print(f"consommation : {mesure['consommation']} kWh")
                print(f"moyenne de référence : {reference:.2f} kWh | seuil : {seuil:.2f} kWh")

    print(f"----- {nombre_anomalies} anomalie(s) détectée(s) -----")


def sauvegarder_donnees(liste_mesures, fichier="consommation_nettoyee.csv"):
    with open (fichier, "w" ) as f:
        f.write("Salle;Jour;Heure;Consommation;Temperature\n")
        for mesure in liste_mesures:
            f.write(f"{mesure["salle"]};{mesure["jour"]};{mesure["heure"]};{mesure["consommation"]};{mesure["temperature"]}\n")
    print(f"\nDonnées sauvegardées dans {fichier}.")


def afficher_menu():
    """Rajouté afin de rendre l'utilisation plus pratique"""

    print("\n===== DONNEES ENERGETIQUES =====\n")
    print("1. Afficher les mesures")
    print("2. Afficher les salles")
    print("3. Rechercher une salle")
    print("4. Afficher les statistiques")
    print("5. Rechercher les anomalies")
    print("6. Sauvegarder les données nettoyees")
    print("7. Afficher le menu")
    print("8. Quitter")


def menu(liste_mesures, salles):

    afficher_menu()
    while True:
        try:
            choix = int(input("\nVotre choix (menu = 7) : "))
        except ValueError:
            print("Choix incorrect, choisir un chiffre entre 1 et 8.")
            continue
        if choix == 1:
            print()
            afficher_mesures(liste_mesures)
        elif choix == 2:
            print()
            afficher_salles(salles)
        elif choix == 3:
            print()
            rechercher_salle(liste_mesures)
        elif choix == 4:
            print()
            afficher_statistiques(liste_mesures)
        elif choix == 5:
            print()
            rechercher_anomalies(liste_mesures, salles)
        elif choix == 6:
            print()
            sauvegarder_donnees(liste_mesures)
        elif choix == 7:
            print()
            afficher_menu()
        elif choix == 8:
            break
        else:
            print("Choix incorrect, choisir un chiffre entre 1 et 8.")


liste_mesures, salles = ouvrir_fichier()
menu(liste_mesures, salles)