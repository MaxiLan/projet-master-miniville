from abc import ABC, abstractmethod


class Entite(ABC):
    """Représente un joueur (robot ou non) et son état courant au cours de la partie."""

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

        Returns
        -------
        int
            Somme d'argent réellement payé, soit min(argent du joueur, somme).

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
        vert = "\033[32m"
        jaune = "\033[33m"
        bleu = "\033[34m"
        violet = "\033[95m"
        rouge = "\033[31m"
        reset = "\033[0m"

        print("Voici votre état")
        print(f"<Argent> : {self.argent}$")

        s = ""
        for monument in self.monuments:
            if monument.est_construit:
                s += f"- {jaune}{monument.nom}{reset} (construit) : {monument.explication()}; \n"
            else:
                s += f"- {jaune}{monument.nom}{reset} (pas construit), prix -> {monument.prix}$ : {monument.explication()}; \n"

        print(f"<Monuments> : \n{s}")

        s = ""
        for carte in self.cartes:
            nums = " ".join([str(num) for num in carte.numeros])
            if carte.couleur == "Bleu":
                s += f"- {bleu}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
            elif carte.couleur == "Vert":
                s += f"- {vert}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
            if carte.couleur == "Violet":
                s += (
                    f"- {violet}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                )
            if carte.couleur == "Rouge":
                s += f"- {rouge}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
        print(f"<Cartes> : \n{s}")

    @abstractmethod
    def lancer(self):
        pass

    @abstractmethod
    def tour(self, banque, reserve, joueurs_restants):
        pass

    @abstractmethod
    def type(self) -> str:
        """Renvoie la classe de l'objet sous forme de str"""
        pass
