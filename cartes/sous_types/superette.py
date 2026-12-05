from cartes.brioche import Brioche


class Superette(Brioche):
    def __init__(self):
        super().__init__("Supérette", 2, [4], "img/superette.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        vert = "\033[32m"
        for monument in joueur_p.monuments:
            if monument.nom == "Centre commercial" and monument.est_construit:
                res = banque.payer(joueur_p, 4)
                print(
                    f"[Joueur {joueur_p.id+1}] {vert}({self.nom}){reset} La banque vous donne {res}$"
                )
            else:
                res = banque.payer(joueur_p, 3)
                print(
                    f"[Joueur {joueur_p.id+1}] {vert}({self.nom}){reset} La banque vous donne {res}$"
                )
            break

    def explication(self) -> str:
        return "Recevez 3 pièces de la banque"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
