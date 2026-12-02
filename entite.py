from abc import ABC, abstractmethod


class Entite(ABC):
    def __init__(self, id: int):
        self._id = id
        self.monuments = []
        self.cartes = []
        self.argent = 0

    @property
    def id(self):
        return self._id

    def recevoir(self, somme: int):
        self.argent += somme

    def payer(self, entite, somme: int):
        """Le joueur paye la banque ou un joueur
        -entite: désigne la banque ou un autre joueur
        -somme: somme à payer
        """
        q = min(somme, self.argent)
        self.argent -= q
        entite.recevoir(q)
        return q  # on renvoie le vrai montant payé

    def ajouter_carte(self, carte):
        self.cartes.append(carte)

    def etat(self):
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
