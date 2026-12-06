from abc import ABC, abstractmethod
from cartes.carte import Carte


class Entite(ABC):
    """Représente un joueur (robot ou non) et son état courant au cours de la partie."""

    def __init__(self, id: int):
        self._id = id
        self.monuments = []
        self.cartes = []
        self._argent = 0

    @property
    def id(self):
        return self._id

    @property
    def argent(self):
        return self._argent

    def recevoir(self, somme: int):
        """
        L'entité reçoit de l'argent.

        Parameters
        ----------
        somme : int
            Somme positive d'argent à recevoir.

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """
        if somme < 0:
            raise ValueError("La somme d'argent à recevoir ne peut pas être négative")

        self._argent += somme

    def payer(self, beneficiaire, somme: int):
        """
        L'entité paye le bénéficiaire.

        Parameters
        ----------
        beneficiaire :  Entite or Banque
            Bénéficiaire du paiement
        somme : int
            Somme positive d'argent à payer.

        Returns
        -------
        int
            Somme d'argent réellement payé, soit min(argent du joueur, somme).

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """

        if somme < 0:
            raise ValueError("La somme d'argent à payer ne peut pas être négative")

        q = min(somme, self.argent)
        self._argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé

    def ajouter_carte(self, carte : Carte):
        """
            Une carte est ajouté aux cartes de l'entité
    
            Parameters
            ----------
            carte : Carte
                Carte ajoutée
    
            Returns
            -------
            None
    
            Raises
            ------
            TypeError
                Si `carte` n'est pas une instance de Carte.
            """

        if not isinstance(carte, Carte):
            raise TypeError("L'objet ajouté doit être une instance de Carte")
        
        self.cartes.append(carte)

    def etat(self):
        """Affiche l'état de l'entité"""
        vert = "\033[32m"
        jaune = "\033[33m"
        bleu = "\033[34m"
        violet = "\033[95m"
        rouge = "\033[31m"
        reset = "\033[0m"

        print("Voici votre état")
        print(f"<Argent> : {self.argent}$")

        s = ""
        for monument in self.monuments:
            if monument.est_construit:
                s += f"- {jaune}{monument.nom}{reset} (construit) : {monument.explication()}; \n"
            else:
                s += f"- {jaune}{monument.nom}{reset} (pas construit), prix -> {monument.prix}$ : {monument.explication()}; \n"

        print(f"<Monuments> : \n{s}")

        s = ""
        for carte in self.cartes:
            nums = " ".join([str(num) for num in carte.numeros])
            if carte.couleur == "Bleu":
                s += f"- {bleu}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
            elif carte.couleur == "Vert":
                s += f"- {vert}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
            if carte.couleur == "Violet":
                s += (
                    f"- {violet}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                )
            if carte.couleur == "Rouge":
                s += f"- {rouge}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
        print(f"<Cartes> : \n{s}")

    @abstractmethod
    def lancer(self):
        pass

    @abstractmethod
    def tour(self, banque, reserve, joueurs_restants):
        pass

    @abstractmethod
    def type(self) -> str:
        """Renvoie la classe de l'objet sous forme de str"""
        pass

    @classmethod #methode de test pour une classe abstraite
    def test_non_regression_entite(cls):
        from banque import Banque
        from cartes.sous_types.ferme import Ferme
        from cartes.sous_types.gare import Gare
        print(
                "======================================== Test sur __init__ ========================================"
            )
        entite1=cls(1)

        assert entite1.argent==0
        assert entite1.id == 1
        assert entite1.cartes == []
        assert entite1.monuments == []

        print (
                "======================================== Test sur recevoir ========================================"
            )
        #Scénario 1 : L'entité 1 reçoit 5€
        entite1=cls(1)
        a=entite1.argent

        entite1.recevoir(5)
        assert entite1.argent == a+5
        
        #Scénario 2 : L'entité 1 reçoit -5€ : erreur
        entite1=cls(1)
        erreur=False
        try :
            entite1.recevoir(-5) 
        except ValueError:
            erreur = True
        
        assert erreur == True

        print("======================================== Test sur payer ========================================")
        #Scénario 1 : L'entité 1 paye la banque : 5€
        banque=Banque()
        entite1=cls(1)
        
        entite1.recevoir(5)

        a=entite1.argent
        b=banque.argent
        
        q=entite1.payer(banque,5)
        
        assert banque.argent==b+5
        assert entite1.argent==a-5
        assert q==5 #q est bien l'argent payé
        
        #Scénario 2 : L'entité 1 paye la banque : 5€ (pas assez de sous)
        banque=Banque()
        entite1=cls(1)

        entite1.recevoir(4)
        
        a=entite1.argent
        b=banque.argent
                
        q=entite1.payer(banque,5)
                
        assert banque.argent==b+q
        assert entite1.argent==0
        assert q==4 #q est bien l'argent payé

        #Scénario 3 : L'entité 1 paye l'entité 2 : 5€
        entite1=cls(1)
        entite2=cls(2)

        entite1.recevoir(5)
        
        a=entite1.argent
        b=entite2.argent
                
        q=entite1.payer(entite2,5)
                
        assert entite2.argent==b+5
        assert entite1.argent==a-5
        assert q==5 #q est bien l'argent payé
                
        #Scénario 4 : L'entité 1 paye l'entité 2 : 5€ (pas assez de sous)
        entite1=cls(1)
        entite2=cls(2)
        
        entite1.recevoir(4)
                
        a=entite1.argent
        b=entite2.argent
                        
        q=entite1.payer(entite2,5)
                        
        assert entite2.argent==b+q
        assert entite1.argent==0
        assert q==4 #q est bien l'argent payé
                
        
        #Scénario 5 : L'entité 1 paye la banque : -5€
        banque=Banque()
        entite1=cls(1)
        erreur=False
        try :
            q=entite1.payer(banque,-5) 
        except ValueError:
            erreur = True
                
        assert erreur == True

        #Scénario 6 : L'entité 1 paye l'entité 2, mais n'a pas de sous
        entite1=cls(1)
        entite2=cls(2)
                
        a=entite1.argent
        b=entite2.argent
        
        q=entite1.payer(entite2,5)
        
        assert entite1.argent==a
        assert entite2.argent==b
        assert q==0 #q est bien l'argent payé

        print (
                "======================================== Test sur ajouter_carte ========================================"
            )
        #Scénario 1 : L'entité 1 ajoute la carte Ferme à son jeu
        entite1=cls(1)
        ferme=Ferme()

        entite1.cartes=[]
        entite1.ajouter_carte(ferme)

        assert entite1.cartes==[ferme]

        #Scénario 2 : L'entité 1 ajoute Banque à son jeu (carte qui n'existe pas)
        entite1=cls(1)
        erreur=False
        try:
            entite1.ajouter_carte(Banque())
        except TypeError:
            erreur=True

        assert erreur is True
        print (
                    "======================================== Test sur etat ========================================"
                )
        #Test à vérifier dans le terminal
        entite1=cls(1)

        entite1.etat()

        entite1.recevoir(6)

        ferme=Ferme()
        entite1.ajouter_carte(ferme)

        gare=Gare()
        entite1.monuments=[gare]
        entite1.monuments[0].est_construit=True

        entite1.etat()
        print('Avant, Entité possède 0 (argent), Aucun (monuments construits), Aucune (cartes) et Après, Entité possède 6 (argent), Gare (monuments construits), Ferme (cartes).')

        print("Tous les tests Entite sont passés ✓")