from abc import ABC

from cartes.carte import Carte


class Roue(Carte, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, "Roue", prix, numeros, img, "Bleu")
