from abc import ABC

from cartes.carte import Carte


class Usine(Carte, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, "Usine", prix, numeros, img, "Vert")
