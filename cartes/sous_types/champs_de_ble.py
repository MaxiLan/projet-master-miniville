from cartes.ble import Ble


class Champs_de_ble(Ble):
    def __init__(self):
        super().__init__("Champs de blé", 1, [1], "img/champs_de_ble.png")
        self._activable = True

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        bleu = "\033[34m"
        res = banque.payer(joueur_p, 1)
        print(
            f"[Joueur {joueur_p.id+1}] {bleu}({self.nom}){reset} La banque vous donne {res}$"
        )

    def explication(self) -> str:
        return "Recevez une pièce de la banque"

    def dessine(self, screen, x, y):
        screen.blit(self.img, (x, y))
