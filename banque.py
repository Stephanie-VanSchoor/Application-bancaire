
import sqlite3


def log(fn):
    def wrapper(*args, **kwargs):
        print(f" -->{fn.__name__}")
        resultat = fn(*args, **kwargs)
        return resultat
    return wrapper


class CompteBancaire:

    nom_banque = "Banque de Belgique"
    nombre_comptes = 0

    def __init__(self, titulaire, solde):
        self.titulaire = titulaire
        self.solde = solde
        self.transactions = []
        CompteBancaire.nombre_comptes += 1

    @classmethod
    def afficher_nombre_comptes(cls):
        print(f"Nombre de comptes créés : {cls.nombre_comptes}")

    @classmethod
    def afficher_banque(cls):
        print(f"Bienvenue chez {cls.nom_banque}")

    @staticmethod
    def verifier_montant(montant):
        return montant > 0

    def __str__(self):
        return f"Titulaire : {self.titulaire}, solde : {self.solde} euros"

    def afficher_type(self):
        print("Compte bancaire")

    @log
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self.transactions.append(
                f"Dépôt +{montant} € -> solde {self.__solde} €"
            )
        else:
            print("Le montant doit être positif !")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self.transactions.append(
                f"Retrait -{montant} € -> solde {self.__solde} €"
            )
        else:
            print("Solde insuffisant")

    @property
    def solde(self):
        return self.__solde

    @solde.setter
    def solde(self, nouveau_solde):
        if nouveau_solde >= 0:
            self.__solde = nouveau_solde
        else:
            print("Le solde ne peut pas être négatif !")


class CompteEpargne(CompteBancaire):

    def __init__(self, titulaire, solde, taux):
        super().__init__(titulaire, solde)
        self.taux = taux

    def afficher_type(self):
        print("Compte épargne")

    def calculer_interets(self):
        interets = self.solde * self.taux
        print(f"Intérêts : {interets} euros")


class CompteCourant(CompteBancaire):

    def __init__(self, titulaire, solde, decouvert):
        super().__init__(titulaire, solde)
        self.decouvert = decouvert

    def afficher_type(self):
        print("Compte courant")


# ==========================================
# FACTORY : création des différents comptes
# ==========================================

class CompteFactory:

    @staticmethod
    def creer_compte(titulaire, solde, type_compte):

        if type_compte == "CompteEpargne":
            return CompteEpargne(titulaire, solde, 0.04)

        elif type_compte == "CompteCourant":
            return CompteCourant(titulaire, solde, 300)

        elif type_compte == "CompteBancaire":
            return CompteBancaire(titulaire, solde)

        else:
            raise ValueError(f"Type de compte inconnu : {type_compte}")


class Banque:

    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher_comptes(self):
        for compte in self.comptes:
            print(compte)

    def charger_depuis_db(self):
        conn = sqlite3.connect("banque.db")

        try:
            for ligne in conn.execute(
                "SELECT titulaire, solde, type FROM comptes"
            ):
                titulaire, solde, type_compte = ligne

                compte = CompteFactory.creer_compte(
                    titulaire, solde, type_compte
                )

                self.comptes.append(compte)

        finally:
            conn.close()


# ==================================================
# DÉMARRAGE
# ==================================================

if __name__ == "__main__":

    ma_banque = Banque("Banque de Belgique")
    ma_banque.charger_depuis_db()

    print("=== Comptes chargés depuis la base ===")
    ma_banque.afficher_comptes()

    for compte in ma_banque.comptes:
        compte.deposer(10)

    print("=== Après dépôt ===")
    ma_banque.afficher_comptes()

    conn = sqlite3.connect("banque.db")

    conn.execute("DELETE FROM comptes")

    for compte in ma_banque.comptes:
        conn.execute(
            "INSERT INTO comptes VALUES (?, ?, ?)",
            (compte.titulaire, compte.solde, type(compte).__name__)
        )

    conn.commit()
    conn.close()

    print("Soldes mis à jour dans banque.db")
