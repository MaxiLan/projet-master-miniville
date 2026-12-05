from cartes.sous_types.special import Special


class Stade(Special):
    def __init__(self):
        super().__init__("Stade", 6, [6], "img/stade.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        violet = "\033[95m"
        res = 0
        for joueur in joueurs_restants:
            res += joueur.payer(joueur_p, 2)
        print(
            f"{violet}({self.nom}){reset} Les autres joueurs vous donnent au total {res}$"
        )

    def explication(self) -> str:
        return "Recevez 2 pièces de la part de chaque autre joueur"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
