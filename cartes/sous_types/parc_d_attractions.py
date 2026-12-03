from cartes.sous_types.monument import Monument


class Parc_d_attractions(Monument):
    def __init__(self):
        super().__init__("Parc d'attractions", 16, "img/parc_d_attractions.png")

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        # if joueur.nb_de == 2:
        # if de.lancer[0] == de.lancer[1]:
        # joueur.relancer(True)
        pass

    def explication(self) -> str:
        return "Si votre jet de dés est un double, rejouez un tour après celui ci"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
