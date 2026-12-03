from abc import ABC

from cartes.carte import Carte


class Vache(Carte, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, "Vache", prix, numeros, img, "Bleu")
