from cartes.ble import Ble


class Verger(Ble):
    def __init__(self):
        super().__init__("Verger", 3, [10], "img/verger.png")
        self._activable = True

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        bleu = "\033[34m"
        reset = "\033[0m"
        res = banque.payer(joueur_p, 3)
        print(
            f"[Joueur {joueur_p.id+1}] {bleu}({self.nom}){reset} La banque vous donne {res}$"
        )

    def explication(self) -> str:
        return "Recevez 3 pièces de la banque"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
