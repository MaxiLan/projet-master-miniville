from cartes.roue import Roue


class Foret(Roue):
    def __init__(self):
        super().__init__("Forêt", 3, [5], "img/foret.png")
        self._activable = True

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        banque.payer(joueur_p, 1)

    def explication(self) -> str:
        return "Recevez 1 pièce de la banque"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
