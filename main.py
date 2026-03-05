#creation de la classe voiture et ses attributs
class Voiture:
    def __init__(self,matricule, marque, couleur):
        self.matricule = matricule
        self.marque = marque
        self.couleur = couleur
#implemetation des methode de la classe voiture
    def afficher_infos_voiture(self):
        print(f"matricule: {self.matricule}, marque: {self.marque}, couleur: {self.couleur}")

#creation de la class parc
class Parc:
    def __init__(self,id,adresse, capacite):
        self.id = id
        self.adresse = adresse
        self.capacite = capacite
        self.listeVoiture=[]



