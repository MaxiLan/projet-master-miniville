from abc import ABC, abstractmethod

# import pygame


class Carte(ABC):
    def __init__(
        self, nom: str, type: str, prix: int, numeros: list, img: str, couleur: str
    ):
        self._nom = nom
        self._type = type
        self._prix = prix
        self._numeros = numeros
        self._img = img  # pygame.image.load(img)
        self._couleur = couleur

    @property
    def nom(self):
        return self._nom

    @property
    def type(self):
        return self._type

    @property
    def prix(self):
        return self._prix

    @property
    def numeros(self):
        return self._numeros

    @property
    def couleur(self):
        return self._couleur

    @property
    def img(self):
        return self._img

    @abstractmethod
    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        """
        Execute l'effet de la carte.

        Parameters
        ----------
        joueur_t : Joueur
            Joueur dont c'est le tour.
        joueur_p : Joueur
            Joueur qui possède la carte.
        liste_joueurs: [Joueur]
            Liste des joueurs de la partie, sans le joueur qui joue.
        banque : Banque
            Banque de la partie
        reserve : Reserve
            Réserve de la partie
        """
        pass

    @abstractmethod
    def dessine(self, screen, x: int, y: int):
        pass
