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
from robot import RobotRandom


class Jeu:
    def __init__(self):
        """
        Initialise la partie: nombre de joueurs, ajout des joueurs à la partie, distribution des cartes/argent de départ
        et joueur qui commence la partie.
        """
        nb_joueurs = 0
        nb_robots = 0
        nb_personnes = 0
        print("Une nouvelle partie commence...")
        time.sleep(1)

        while True:
            try:
                nb_joueurs = int(input("Nombre de joueurs (entre 2 et 4): "))
            except ValueError:
                print("Veuillez entrer un nombre entier valide.")
                continue

            if 2 <= nb_joueurs <= 4:
                break

            print("Veuillez entrer un nombre entre 2 et 4.")

        while True:
            try:
                nb_personnes = int(input("Nombre de vraies personnes (hors bot) : "))
            except ValueError:
                print("Veuillez entrer un nombre entier valide.")
                continue

            if 0 <= nb_personnes <= nb_joueurs:
                nb_robots = nb_joueurs - nb_personnes
                break

            print(f"Veuillez entrer un nombre entre 0 et {nb_joueurs}.")

        print(
            f"\nLa partie sera donc composée de {nb_joueurs-nb_robots} joueur.euse(s) (vous) et de {nb_robots} robot(s)"
        )

        if nb_personnes > 1:
            print(
                f"Les numéros de 1 à {nb_personnes} vous sont attribués, choisissez entre vous vos numéros..."
            )
        elif nb_personnes == 1:
            print("Le numéro 1 vous est attribué")

        time.sleep(1)

        # id du joueur dont c'est le tour
        self._joueur_courant = 0
        if nb_personnes > 1:
            while True:
                try:
                    self._joueur_courant = int(
                        input(
                            "Quel joueur.euse a visité un parc d'attractions le plus récemment (numéro du joueur) : "
                        )
                    )
                except ValueError:
                    print("Veuillez entrer un nombre entier valide.")
                    continue

                if 1 <= self._joueur_courant <= nb_joueurs:
                    break

                print(f"Veuillez entrer un nombre entre 1 et {nb_joueurs}.")
            self._joueur_courant = self._joueur_courant - 1

        self._banque = Banque()
        self._reserve = Reserve()
        self._nb_joueurs = nb_joueurs
        self._joueurs = []
        self._est_fini = False

        for i in range(nb_joueurs - nb_robots):
            joueur = Joueur(i)

            # argent de départ
            self._banque.payer(joueur, 3)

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
            ]
            self._joueurs.append(joueur)

        for i in range(nb_robots):
            joueur = RobotRandom(nb_joueurs - nb_robots + i)

            # argent de départ
            self._banque.payer(joueur, 3)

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
            ]
            self._joueurs.append(joueur)

    @property
    def est_fini(self):
        return self._est_fini

    def jouer(self):
        """Réalise le tour complet du joueur courant"""
        jaune = "\033[33m"
        reset = "\033[0m"

        joueur = self._joueurs[self._joueur_courant]
        # joueur.dessine(screen)

        # liste des joueurs sans le joueur actif
        joueurs_restants = [j for j in self._joueurs if j.id != self._joueur_courant]

        print(
            f"===================================Le joueur {self._joueur_courant+1} joue son tour==================================="
        )
        time.sleep(1)
        joueur.etat()
        time.sleep(1.5)
        double = joueur.tour(self._banque, self._reserve, joueurs_restants)

        # fin de la partie si un joueur a construit tous ses monuments
        self._est_fini = all([monument.est_construit for monument in joueur.monuments])
        if self._est_fini:
            print(f"Le joueur {self._joueur_courant+1} a gagné !")
            return

        # le joueur rejoue avec le parc d'attractions
        if double:
            for monument in joueur.monuments:
                if monument.nom == "Parc d'attractions" and monument.est_construit:
                    print(f"{jaune}(Parc d'attractions){reset} Vous rejouez !")
                    joueur.tour(self._banque, self._reserve, joueurs_restants)
                    break

        # fin de la partie si un joueur a construit tous ses monuments après un 2nd tour
        self._est_fini = all([monument.est_construit for monument in joueur.monuments])
        if self._est_fini:
            print(f"Le joueur {self._joueur_courant+1} a gagné !")
            return
        self._joueur_courant = (self._joueur_courant + 1) % self._nb_joueurs

        input("\n>> Continuer [Entrée] <<")

    @staticmethod
    def test_non_regression_jeu() :
        print("======================================== Test sur __init__ ========================================")
        #Scénario 1 : 3 joueurs dont 2 personnes réelles, Joueur 2 (indice réel, équivalent à 1 en python) commence
        with patch("builtins.input",  side_effect=["3", "2", "2" ]):
            jeu=Jeu()

        assert jeu._nb_joueurs == 3
        assert jeu._nb_personnes == 2
        assert jeu._joueur_courant == 1
        assert len(jeu._joueurs) == 3
        assert isinstance(jeu._joueurs[0], Joueur)
        assert isinstance(jeu._joueurs[2], RobotRandom)
        assert jeu._joueurs[0].argent == 3
        assert jeu._joueurs[2].argent == 3
        assert isinstance(jeu._joueurs[0].cartes[0], Champs_de_ble)
        assert isinstance(jeu._joueurs[0].monuments[0], Gare)
        assert isinstance(jeu._joueurs[2].cartes[0], Champs_de_ble)
        assert isinstance(jeu._joueurs[2].monuments[0], Gare)
        assert jeu._banque.argent == 171 - 9
        assert jeu.est_fini is False

        print("======================================== Test sur jouer ========================================")
        #Scénario 1 : même configuration que au-dessus, passage au joueur suivant (3) à la fin du tour
        avant = jeu._joueur_courant

        with patch("builtins.input",  side_effect=["n", "n", "[Entrée]" ]):
            jeu.jouer()

        assert jeu._joueur_courant == (avant + 1)% jeu._nb_joueurs #à la fin, on passe au joueur suivant
        assert jeu._joueur_courant == 2
        assert jeu.est_fini is False


        #Scénario 2 : même configuration que le premier scénario, avec tous les monuments construits
        #sauf le centre commercial (éviter de finir), avec le joueur 1 (joueur réel), qui rejoue. PAS FINI
        jeu._joueur_courant=0

        for k in jeu._joueurs:
            if k.id==jeu._joueur_courant:
                z=k

        for i in range (len(z.monuments)):
            if i!=1:
                z.monuments[i].est_construit = True

        with (patch("builtins.input",side_effect=["y", "n", "n", "n", "y", "n", "n", "n","[Entrée]"]),
            patch("random.randint", side_effect=[4, 4, 4, 1])): #double fixé
            jeu.jouer()

        assert jeu._joueur_courant == 1
        assert jeu.est_fini is False

        #Scénario 3 : même configuration que au-dessus, avec le joueur 2 qui a tous les monuments : fin du jeu
        avant = jeu._joueur_courant
        for k in jeu._joueurs:
            if k.id==jeu._joueur_courant:
                z=k
        for i in range (len(z.monuments)-1):
            z.monuments[i].est_construit = True
        z.recevoir(13)

        with patch("builtins.input", side_effect=["y", "n", "y", "Parc d'attractions", "[Entrée]" ]):
            jeu.jouer()

        assert jeu._joueur_courant == 2
        assert jeu.est_fini is True
        print("Tous les tests sont passés ✓")
