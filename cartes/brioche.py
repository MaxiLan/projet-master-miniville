from abc import ABC

from cartes.carte import Carte


class Brioche(Carte, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, "Brioche", prix, numeros, img, "Vert")
