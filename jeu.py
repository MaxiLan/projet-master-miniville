import time

from banque import Banque
from cartes.sous_types.boulangerie import Boulangerie
from cartes.sous_types.centre_commercial import Centre_commercial
from cartes.sous_types.centre_d_affaires import Centre_d_affaires
from cartes.sous_types.chaine_de_television import Chaine_de_television
from cartes.sous_types.champs_de_ble import Champs_de_ble
from cartes.sous_types.fabrique_de_meubles import Fabrique_de_meubles
from cartes.sous_types.ferme import Ferme
from cartes.sous_types.foret import Foret
from cartes.sous_types.fromagerie import Fromagerie
from cartes.sous_types.gare import Gare
from cartes.sous_types.marche_de_fruits_et_legumes import Marche_de_fruits_et_legumes
from cartes.sous_types.mine import Mine
from cartes.sous_types.parc_d_attractions import Parc_d_attractions
from cartes.sous_types.restaurant import Restaurant
from cartes.sous_types.stade import Stade
from cartes.sous_types.superette import Superette
from cartes.sous_types.tour_radio import Tour_radio
from cartes.sous_types.verger import Verger
from joueur import Joueur
from reserve import Reserve


class Jeu:
    def __init__(self, nb_joueurs):
        self.banque = Banque()
        self.reserve = Reserve()
        self.nb_joueurs = nb_joueurs
        self.joueurs = []
        self.joueur_courant = 0  # id du joueur dont c'est le tour
        self.est_fini = False

        """Initialisation de la partie :
            - ajout des joueurs à la partie 
            - distribution des cartes de départ
            - joueur qui débute la partie """
        if nb_joueurs <= 1:
            raise ValueError("Il n'y a pas assez de joueurs pour lancer la partie.")
        elif nb_joueurs >= 5:
            raise ValueError("Il y a trop de joueurs pour lancer la partie.")

        for i in range(nb_joueurs):
            joueur = Joueur(i)

            # argent de départ
            self.banque.payer(joueur, 3)

            # cartes de départ
            joueur.monuments = [
                Gare(),
                Centre_commercial(),
                Tour_radio(),
                Parc_d_attractions(),
            ]
            joueur.cartes = [
                Champs_de_ble(),
                Boulangerie(),
                Mine(),  # pour tester
                Restaurant(),
                Stade(),
                Superette(),
                Tour_radio(),
                Verger(),
                Fromagerie(),
                Marche_de_fruits_et_legumes(),
                Chaine_de_television(),
                Fabrique_de_meubles(),
                Foret(),
                Ferme(),
                Centre_d_affaires(),
            ]
            self.joueurs.append(joueur)

        """
        S = []
        k = int(
            input(
                "Qui est le joueur qui a visité un parc d'attractions le plus récemment ?"
            )
        )
        S.append(
            self.joueurs[k - 1 :]
        )  # décalage d'indice car joueur 0 ici = joueur 1 réellement
        S.append(self.joueurs[0 : k - 1])
        self.joueurs = S[0] + S[1]
        """

    def jouer(self, screen):
        """Réalise un tour de jeu (chacun des joueurs de la partie joue)"""
        joueur = self.joueurs[self.joueur_courant]
        joueur.dessine(screen)
        # liste des joueurs sans le joueur actif
        joueurs_restants = [j for j in self.joueurs if j.id != self.joueur_courant]

        print(f"----------Le joueur {self.joueur_courant+1} joue son tour----------")
        time.sleep(1)
        joueur.etat()
        time.sleep(3)
        double = joueur.tour(self.banque, self.reserve, joueurs_restants)

        # le joueur rejoue avec le parc d'attractions
        if double:
            for monument in joueur.monuments:
                if monument.nom == "Parc d'attractions" and monument.est_construit:
                    print("(Parc d'attractions) Vous rejouez !")
                    joueur.tour(self.banque, self.reserve, joueurs_restants)
                    break

        input("> Continuer [entrée] <")

        # fin de la partie si un joueur possède tous les monuments
        self.est_fini = all([monument.est_construit for monument in joueur.monuments])
        if self.est_fini:
            print(f"Le joueur {self.joueur_courant+1} a gagné !")
        self.joueur_courant = (self.joueur_courant + 1) % self.nb_joueurs
