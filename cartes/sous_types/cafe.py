from cartes.tasse import Tasse


class Cafe(Tasse):
    def __init__(self):
        super().__init__("Café", 2, [3], "img/cafe.png")
        self._activable = True

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        rouge = "\033[31m"
        for monument in joueur_p.monuments:
            if monument.nom == "Centre commercial":
                if monument.est_construit:
                    res = joueur_t.payer(joueur_p, 2)
                    print(
                        f"{rouge}({self.nom}){reset} Vous donnez {res}$ au joueur {joueur_p.id+1}"
                    )
                    break
                else:
                    res = joueur_t.payer(joueur_p, 1)
                    print(
                        f"{rouge}({self.nom}){reset} Vous donnez {res}$ au joueur {joueur_p.id+1}"
                    )
                    break

    def explication(self) -> str:
        return "Recevez 1 pièce du joueur qui a lancé les dés"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
