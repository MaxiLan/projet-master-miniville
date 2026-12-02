import copy
import random
import time

from entite import Entite


class RobotRandom(Entite):
    def __init__(self, id: int):
        super().__init__(id)

    def lancer(self):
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
                print("Vous lancez 2 dés...")
                time.sleep(1)
                de1 = random.randint(1, 6)
                print(f"Le premier lancer donne {de1}")
                de2 = random.randint(1, 6)
                print(f"Le deuxième lancer donne {de2}")
                de = de1 + de2
                print(f"Le total est donc {de}")
                if de1 == de2:
                    double = True
            else:
                print("Vous lancez un dé...")
                time.sleep(1)
                de = random.randint(1, 6)
                print(f"Le résultat est {de}")
        else:
            print("Vous lancez un dé...")
            time.sleep(1)
            de = random.randint(1, 6)
            print(f"Le résultat est {de}")

        return de, double

    def tour(self, banque, reserve, joueurs_restants):
        """Réalise un tour du joueur"""
        de, double = self.lancer()

        # la tour radio permet de relancer les dés
        for monument in self.monuments:
            if monument.nom == "Tour radio" and monument.est_construit:
                p=np.random.randint(0,1)
                if p==0:
                    de = self.lancer()
                    break
                else :
                    break

        # active les effets des cartes du joueur
        for carte in self.cartes:
            if de in carte.numeros and carte.couleur!= "Rouge":
                carte.effet(self, self, joueurs_restants, banque, reserve)

        # regarder chez les autres joueurs si l'effet est activable
        for j in joueurs_restants:
            for carte in j.cartes:
                if de in carte.numeros and (carte.couleur=="Bleu" or carte.couleur=="Rouge"):
                    carte.effet(self, j, joueurs_restants, banque, reserve)

        print(f"\nVous avez maintenant {self.argent}$ \n")

        # choix des monuments/cartes

        permis_construire=False
        k=np.random.randint(0,1)
        if k==0:
            permis_construire=True
            m=[]
            for i in (len(self.monuments)):
                if self.argent >= i.prix:
                    if i.est_construit == False:
                        m.append[i]
            if (len(m))!=0:
                p=np.random.randint(0,len(m))
                monument=m[p]
                self.payer(banque, monument.prix)
                print(f"Vous avez construit le monument : {nom}")
                print(f"\nVous avez maintenant {self.argent}$ \n")

        if not permis_construire:
            reserve.etat()

        if not permis_construire:
            k=np.random.randint(0,1)
            if k==0:
                permis_construire=True
                m=[]
                m1=[]
                for carte in reserve.cartes:
                    if carte[1]>0:
                        m.append(carte[0])
                for i in (len(m)):
                    if self.argent >= m[i].prix:
                        m1.append[i]
                if (len(m1))!=0:
                    p=np.random.randint(0,len(m1)-1)
                    bat=m1[p]
                    self.payer(banque, bat.prix)
                    print(f"Vous avez construit le batiment : {bat}")
                    print(f"\nVous avez maintenant {self.argent}$ \n")

        return double # renvoie un booléen pour savoir si le joueur rejoue 
