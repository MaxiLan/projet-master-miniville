from cartes.tasse import Tasse


class Restaurant(Tasse):
    def __init__(self):
        super().__init__("Restaurant", 3, [9, 10], "img/restaurant.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        rouge = "\033[31m"
        for monument in joueur_p.monuments:
            if monument.nom == "Centre commercial" and monument.est_construit:
                res = joueur_t.payer(joueur_p, 3)
                print(
                    f"[Joueur {joueur_p.id+1}] {rouge}({self.nom}){reset} Le joueur {joueur_t.id+1} vous donne {res}"
                )
            else:
                res = joueur_t.payer(joueur_p, 2)
                print(
                    f"[Joueur {joueur_p.id+1}] {rouge}({self.nom}){reset} Le joueur {joueur_t.id+1} vous donne {res}"
                )

            break

    def explication(self) -> str:
        return "Recevez 2 pièces du joueur qui a lancé les dés"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
