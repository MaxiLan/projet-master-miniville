from cartes.usine import Usine


class Fabrique_de_meubles(Usine):
    def __init__(self):
        super().__init__("Fabrique de meubles", 3, [8], "img/fabrique_de_meubles.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        vert = "\033[32m"
        s = 0
        for carte in joueur_p.liste_cartes:
            if carte.type == "Roue":
                s += banque.payer(joueur_p, 3)
        print(
            f"[Joueur {joueur_p.id+1}] {vert}({self.nom}){reset} La banque vous donne {s}$"
        )

    def explication(self) -> str:
        return "Recevez 3 pièces de la banque pour chaque établissement de type 'Roue' que vous possédez"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
