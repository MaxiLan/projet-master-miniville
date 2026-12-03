from entite import Entite


class Banque:
    def __init__(self):
        self.argent = 171

    def recevoir(self, somme: int):
        """
        La banque reçoit de l'argent.

        Parameters
        ----------
        somme : int
            Somme positive d'argent à recevoir.

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """
        if somme < 0:
            raise ValueError("La somme d'argent à recevoir ne peut pas être négative")

        self.argent += somme

    def payer(self, beneficiaire: Entite, somme: int):
        """
        La banque paye le bénéficiaire.

        Parameters
        ----------
        beneficiaire :  Entite
            Bénéficiaire du paiement
        somme : int
            Somme positive d'argent à payer.

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """
        if somme < 0:
            raise ValueError("La somme d'argent à payer ne peut pas être négative")

        q = min(somme, self.argent)
        self.argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé
