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
        self._argent += somme

    def payer(self, beneficiaire, somme: int):
        """Le joueur paye le bénéficiaire
        -bénéficiaire: objet Banque ou Entite
        -somme: somme à payer
        """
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
            construit = "" if monument.est_construit else "pas "
            s += f"- {monument.nom} {monument.prix}$ ({construit}construit); \n"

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
