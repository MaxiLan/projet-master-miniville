import copy
import random
import time

from entite import Entite


class Joueur(Entite):
    def __init__(self, id: int):
        super().__init__(id)

    def lancer(self) -> tuple[int, bool]:
        """Lance un ou deux dés selon l'état du joueur

        Returns
        -------
        q : int
            Valeur du dé ou somme des deux dés lancés.
        double : bool
            Booléan étant vrai s'il y a deux dés et qu'ils ont la même valeur, faux sinon.

        """
        de = 0
        nb_des = 1
        double = False

        for monument in self.monuments:
            if monument.nom == "Gare" and monument.est_construit:
                nb_des = 2

        if nb_des == 2:
            if (
                input("(Gare) Vous avez 2 dés. Voulez-vous lancer les deux ? [y/n] ")
                == "y"
            ):
                input("> Lancer les 2 dés [Entrée]  <")
                print("Vous lancez 2 dés...")
                time.sleep(1)
                de1 = random.randint(1, 6)
                print(f"Le premier lancer donne {de1}")
                de2 = random.randint(1, 6)
                print(f"Le deuxième lancer donne {de2}")
                de = de1 + de2
                print(f"Le total est donc {de}")
                time.sleep(0.5)
                if de1 == de2:
                    double = True
            else:
                input("> Lancer le dé [Entrée]  <")
                print("Vous lancez un dé...")
                time.sleep(1)
                de = random.randint(1, 6)
                print(f"Le résultat est {de}")
                time.sleep(0.5)
        else:
            input("> Lancer le dé [Entrée]  <")
            print("Vous lancez un dé...")
            time.sleep(1)
            de = random.randint(1, 6)
            print(f"Le résultat est {de}")
            time.sleep(0.5)

        return de, double

    def tour(self, banque, reserve, joueurs_restants):
        """Réalise un tour du joueur"""
        jaune = "\033[33m"
        reset = "\033[0m"

        de, double = self.lancer()

        # la tour radio permet de relancer les dés
        for monument in self.monuments:
            if monument.nom == "Tour radio" and monument.est_construit:
                if (
                    input(
                        f"{jaune}(Tour radio){reset} Voulez-vous relancer vos dés ? [y/n] "
                    )
                    == "y"
                ):
                    de, double = self.lancer()
                    break

        # active les effets des cartes du joueur
        for carte in self.cartes:
            if de in carte.numeros and carte.couleur != "Rouge":
                carte.effet(self, self, joueurs_restants, banque, reserve)

        # regarder chez les autres joueurs si l'effet est activable
        for j in joueurs_restants:
            for carte in j.cartes:
                if de in carte.numeros and (
                    carte.couleur == "Bleu" or carte.couleur == "Rouge"
                ):
                    carte.effet(self, j, joueurs_restants, banque, reserve)

        print(f"\nVous avez maintenant {self.argent}$ \n")

        # choix des monuments/cartes
        continuer = True

        while (
            continuer
            and input("Voulez-vous construire un de vos monuments ? [y/n] ") == "y"
        ):
            nom = input("Entrez le choix du monument (nom du monument) : ")
            cpt = 0
            for monument in self.monuments:
                if nom == monument.nom:
                    if self.argent >= monument.prix:
                        monument.est_construit = True
                        self.payer(banque, monument.prix)
                        print(f"Vous avez construit le monument : {nom}")
                        print(f"\nVous avez maintenant {self.argent}$ \n")
                        continuer = False
                        break
                    else:
                        print("Vous n'avez pas assez d'argent")
                        break
                cpt += 1
            if cpt == 4:
                print("Ce monument n'existe pas")

        if continuer:
            reserve.etat()
        while continuer and input("Voulez-vous acheter un bâtiment ? [y/n] ") == "y":
            nom = input("Entrez le choix du bâtiment (nom de la carte) : ")
            cpt = 0
            for carte in reserve.cartes:
                if nom == carte[0].nom:
                    if self.argent >= carte[0].prix:
                        if carte[1] > 0:
                            self.payer(banque, carte[0].prix)
                            carte[1] -= 1
                            # on ajoute une copie de la carte au joueur
                            self.ajouter_carte(copy.deepcopy(carte[0]))
                            print(f"Vous avez acheté le bâtiment : {nom}")
                            print(f"\nVous avez maintenant {self.argent}$ \n")
                            continuer = False
                            break
                        else:
                            print("Cette carte est épuisée")
                            break
                    else:
                        print("Vous n'avez pas assez d'argent")
                        break
                cpt += 1
            if cpt == len(reserve.cartes):
                print(
                    "Ce bâtiment n'existe pas"
                )  # traverse toutes les cartes de la reserve sans trouver
        return double  # renvoie un booléen pour savoir si le joueur rejoue

    def dessine(self, screen):  # NON FONCTIONNEL
        """Dessine ce qui est necéssaire pour le tour du joueur"""
        pass
        """
        print("dessine....")
        screen.fill("white")

        font1 = pygame.font.SysFont("Adwaita Mono", 20)
        txt1 = font1.render(f"Le joueur {self.id+1} joue son tour", True, (0, 0, 0))
        screen.blit(txt1, (screen.get_width() // 2 - txt1.get_width() // 2, 0))

        font2 = pygame.font.SysFont("Adwaita Mono", 15)
        txt2 = font2.render(f"Voici vos cartes :", True, (0, 0, 0))
        screen.blit(txt2, (0, txt1.get_height()))

        # largeur/hauteur des cartes
        w = 130
        l = 200

        delta = 10
        nb_cartes_lignes = screen.get_width() // (w + delta)
        for i in range(len(self.cartes)):
            x = (i % nb_cartes_lignes) * (w + delta)
            y = (i // nb_cartes_lignes) * (l + delta) + 50
            self.cartes[i].dessine(screen, x, y)

        pygame.display.flip()
        """
