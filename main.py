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
    def entrer_voiture(self,voiture):
        if voiture  in self.listeVoiture:
            print("la voiture est deja dans le parc")
        elif len(self.listeVoiture) >= self.capacite:
            print("desole,le parc est deja plein")
        else:
            self.listeVoiture.append(voiture)
            print(f"{voiture.matricule} est entree dans le parc")

    def sortir_voiture(self,voiture):
        if voiture not in self.listeVoiture:
            print("cette voiture ne se trouve pas dans le parc")
        else:
            self.listeVoiture.remove(voiture)
            print(f"{voiture.matricule}  a ete retirer du parc")
            self.calculNbre_place_libre()

    def calculNbre_place_libre(self):
        place_libre=self.capacite - len(self.listeVoiture)
        print(f"le nombre de place libre est: {place_libre}")
        return place_libre

#creation d'un objet parc avec la capacite de 3 voiture
p1=Parc(2,"1055 bancroft",3)
#creation des voitures
v1=Voiture(1158,"toyota","blue")
v2=Voiture(1148,"BMW","gris")
v3=Voiture(1158,"Ford","blanc")
#entrer les voitures dans le parc et verifier la capacite
p1.entrer_voiture(v1)
p1.entrer_voiture(v2)
p1.entrer_voiture(v3)

#sortir une voiture dans le parc et afficher les places libres
p1.sortir_voiture(v1)










