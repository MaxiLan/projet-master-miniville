from abc import ABC, abstractmethod


class Entite(ABC):
    def __init__(self, id: int):
        self._id = id
        self.monuments = []
        self.cartes = []
        self._argent = 0

    @property
    def id(self):
        return self._id

    @property
    def argent(self):
        return self._argent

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

        self._argent += somme

    def payer(self, beneficiaire, somme: int):
        """
        La banque paye le bénéficiaire.

        Parameters
        ----------
        beneficiaire :  Entite or Banque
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
        self._argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé

    def ajouter_carte(self, carte):
        self.cartes.append(carte)

    def etat(self):
        """Affiche l'état de l'entité"""

        print("Voici votre état")
        print(f"<Argent> : {self.argent}$")

        s = ""
        for monument in self.monuments:
            if monument.est_construit:
                s += f"- - {monument.nom} (construit); \n"
            else:
                s += f"- {monument.nom} (pas construit)  -> prix : {monument.prix}$; \n"

        print(f"<Monuments> : \n{s}")

        s = ""
        for carte in self.cartes:
            s += f"- {carte.nom}; \n"
        print(f"<Cartes> : \n{s}")

    @abstractmethod
    def lancer(self):
        pass

    @abstractmethod
    def tour(self, banque, reserve, joueurs_restants):
        pass
