from cartes.roue import Roue


class Mine(Roue):
    def __init__(self):
        super().__init__("Mine", 6, [9], "img/mine.png")
        self._activable = True

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        bleu = "\033[34m"
        res = banque.payer(joueur_p, 5)
        print(
            f"[Joueur {joueur_p.id+1}] {bleu}({self.nom}){reset} La banque vous donne {res}$"
        )

    def explication(self) -> str:
        return "Recevez 5 pièces de la banque"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
