#creation de la classe voiture et ses attributs
class voiture:
    def __init__(self,matricule, marque, couleur):
        self.matricule = matricule
        self.marque = marque
        self.couleur = couleur
#implemetation des methode de la classe voiture
    def afficher_infos_voiture(self):
        print(f"matricule: {self.matricule}, marque: {self.marque}, couleur: {self.couleur}")


