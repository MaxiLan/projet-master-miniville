from entite import Entite 

class Banque:
    def __init__(self):
        self.piece_1 = 36
        self.piece_5 = 9
        self.piece_10 = 9

    @property
    def argent(self):
        return self.piece_1 + 5 * self.piece_5 + 10 * self.piece_10

    def payer(self, beneficiaire : Entite, somme: int):
        """La banque paye le beneficiaire 
        -beneficiaire: désigne la banque ou un autre joueur
        -somme: somme à payer
        """
        q = min(somme, self.argent)
        self.argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé
