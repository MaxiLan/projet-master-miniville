from entite import Entite 

class Banque:
    def __init__(self):
        self.argent = 171

    def recevoir(self, somme: int):
        self.argent += somme

    def payer(self, beneficiaire : Entite, somme: int):
        """La banque paye le beneficiaire 
        -beneficiaire: désigne la banque ou un autre joueur
        -somme: somme à payer
        """
        q = min(somme, self.argent)
        self.argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé
