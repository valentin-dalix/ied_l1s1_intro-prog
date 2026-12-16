#Exemples du cours

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def norme(self):
        return (self.x**2 + self.y**2) ** 0.5


p = Point(3, 4)
print(p.norme())

class Animal:
    def __init__(self, nom):
        self.nom = nom
    def crier(self):
        print("...")

class Chien(Animal):
    def crier(self):
        print("Wouf !")

class Chat(Animal):
    def crier(self):
        print("Miaou !")

a = Chien("Rex")
a.crier()
Chat("Felix").crier()


#1
class Voiture:
    def __init__(self, marque, modele):
        self.marque = marque
        self.modele = modele

    def afficher(self):
        print(self.marque, self.modele)

v = Voiture(input("Marque : "), input("Modèle : "))
v.afficher()

#2
class Compte:
    def __init__(self, solde=0):
        self.solde = solde

    def consulter(self):
        print("Solde du compte :", self.solde, "euros")

    def depot(self, montant):
        self.solde += montant

    def retrait(self, montant):
        self.solde -= montant

v = Compte()
v.depot(int(input("Montant à déposer :")))
v.retrait(int(input("Montant à retirer :")))
v.consulter()

#3
class Personne:
    def __init__(self, nom):
        self.nom = nom

class Employe(Personne):
    def __init__(self, nom, salaire):
        self.nom = nom
        self.salaire = salaire

#4
class Pile:
    def __init__(self):
        self.items = []
    def empiler(self, x):
        self.items.append(x)
    def depiler(self):
        if self.items:
            return self.items.pop()
    def est_vide(self):
        return len(self.items) == 0