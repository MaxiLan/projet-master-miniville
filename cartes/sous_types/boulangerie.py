from cartes.brioche import Brioche


class Boulangerie(Brioche):
    def __init__(self):
        super().__init__("Boulangerie", 1, [2, 3], "img/boulangerie.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        vert = "\033[32m"
        for monument in joueur_p.monuments:
            if monument.nom == "Centre commercial" and monument.est_construit:
                res = banque.payer(joueur_p, 2)
                print(f"{vert}({self.nom}){reset} La banque vous donne {res}$")
            else:
                res = banque.payer(joueur_p, 1)
                print(f"{vert}({self.nom}){reset} La banque vous donne {res}$")
            break

    def explication(self) -> str:
        return "Recevez 1 pièce de la banque"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
