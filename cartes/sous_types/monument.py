from abc import ABC

from cartes.antenne import Antenne


class Monument(Antenne, ABC):
    def __init__(self, nom: str, prix: int, img: str):
        super().__init__(nom, prix, [], img)
        self.est_construit = False
