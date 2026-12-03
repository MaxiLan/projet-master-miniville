from abc import ABC

from cartes.carte import Carte


class Ble(Carte, ABC):
    def __init__(self, nom: str, prix: int, numeros: list, img: str):
        super().__init__(nom, "Blé", prix, numeros, img, "Bleu")
