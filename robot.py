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
            k=random.randint(0,1)
            if k==0:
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
                p=random.randint(0,1)
                if p==0:
                    de, double = self.lancer()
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
        permis_construire = True
        k=random.randint(0,1)
        if k==0:
            m=[]
            for i in range (len(self.monuments)):
                if self.argent >= self.monuments[i].prix and not self.monuments[i].est_construit:
                    m.append(self.monuments[i])
            if len(m)!=0:
                permis_construire=False
                p=random.randint(0,len(m)-1)
                mon=m[p]
                mon.est_construit = True
                self.payer(banque, mon.prix)
                print(f"Vous avez construit le monument : {mon.nom}")
                print(f"\nVous avez maintenant {self.argent}$ \n")
            

        if permis_construire:
            reserve.etat()
        l=random.randint(0,1)
        if permis_construire and l==0:
            permis_construire=False
            m=[]
            
            for i in range (len(reserve.cartes)):
                if reserve.cartes[i][1] >0:
                    if self.argent>=reserve.cartes[i][0].prix:
                        m.append(reserve.cartes[i][0])
            if len(m)!=0:
                p=random.randint(0,len(m)-1)
                bat=m[p]
                self.payer(banque, bat.prix)
                for j in range (len(reserve.cartes)):
                    if bat.nom==reserve.cartes[j][0].nom:
                        reserve.cartes[j][1] -= 1
            # on ajoute une copie de la carte au joueur
                self.ajouter_carte(copy.deepcopy(bat))
                print(f"Vous avez acheté le bâtiment : {bat.nom}")
                print(f"\nVous avez maintenant {self.argent}$ \n")

        return double  # renvoie un booléen pour savoir si le joueur rejoue
