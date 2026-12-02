from abc import ABC

from cartes.antenne import Antenne


class Special(Antenne, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, prix, numeros, img)
