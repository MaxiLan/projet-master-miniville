from cartes.sous_types.spécial import Special


class Chaine_de_television(Special):
    def __init__(self):
        super().__init__("Chaine de télévision", 7, [6])

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        k=input("Quel joueur choisissez-vous ?")
        for x in liste_joueurs:
            if k==x.id+1:
                res=x.payer(joueur_p,5)
                print(f"(Chaine de télévision) La banque donne {res} à {joueur_p}")