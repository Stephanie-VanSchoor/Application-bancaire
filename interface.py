# ==================================================
# IMPORTS
# ==================================================

import tkinter as tk
import banque
import sqlite3


# ==================================================
# CHARGEMENT DES COMPTES
# ==================================================

ma_banque = banque.Banque("Banque de Belgique")
ma_banque.charger_depuis_db()


# ==================================================
# FENÊTRE
# ==================================================

fenetre = tk.Tk()
fenetre.title("Ma banque")
fenetre.geometry("450x650")
fenetre.configure(bg="#f0f0f0")

label = tk.Label(fenetre, text="Ma Banque",
                 font=("Arial", 16, "bold"),
                 bg="#f0f0f0")
label.pack(pady=10)

tk.Label(fenetre, text="Comptes", bg="#f0f0f0").pack()
liste = tk.Listbox(fenetre, width=45, height=6, font=("Arial", 11))
liste.pack(pady=5)

tk.Label(fenetre, text="Montant :", bg="#f0f0f0").pack()
champ_montant = tk.Entry(fenetre, font=("Arial", 11))
champ_montant.pack(pady=5)

tk.Label(fenetre, text="Historique", bg="#f0f0f0").pack()
liste_historique = tk.Listbox(fenetre, width=45, height=6, font=("Arial", 11))
liste_historique.pack(pady=5)


# ==================================================
# FONCTIONS
# ==================================================

def afficher_comptes():
    liste.delete(0, tk.END)
    for compte in ma_banque.comptes:
        liste.insert(tk.END, f"{compte.titulaire} : {compte.solde} €")


def afficher_historique():
    liste_historique.delete(0, tk.END)
    selection = liste.curselection()
    if not selection:
        return
    index = selection[0]
    compte = ma_banque.comptes[index]
    for ligne in compte.transactions:
        liste_historique.insert(tk.END, ligne)


def sauvegarder():
    conn = sqlite3.connect("banque.db")
    conn.execute("DELETE FROM comptes")
    for compte in ma_banque.comptes:
        conn.execute(
            "INSERT INTO comptes VALUES (?, ?, ?)",
            (compte.titulaire, compte.solde, type(compte).__name__)
        )
    conn.commit()
    conn.close()


def deposer():
    selection = liste.curselection()
    if not selection:
        return
    if not champ_montant.get():
        return
    index = selection[0]
    compte = ma_banque.comptes[index]
    montant = float(champ_montant.get())
    compte.deposer(montant)
    afficher_comptes()
    afficher_historique()
    sauvegarder()


def retirer():
    selection = liste.curselection()
    if not selection:
        return
    if not champ_montant.get():
        return
    index = selection[0]
    compte = ma_banque.comptes[index]
    montant = float(champ_montant.get())
    compte.retirer(montant)
    afficher_comptes()
    afficher_historique()
    sauvegarder()


# ==================================================
# DÉMARRAGE
# ==================================================

afficher_comptes()

bouton_deposer = tk.Button(fenetre, text="Déposer",
                           command=deposer,
                           bg="#4CAF50", fg="white",
                           font=("Arial", 11, "bold"),
                           width=20)
bouton_deposer.pack(pady=5)

bouton_retirer = tk.Button(fenetre, text="Retirer",
                           command=retirer,
                           bg="#f44336", fg="white",
                           font=("Arial", 11, "bold"),
                           width=20)
bouton_retirer.pack(pady=5)

fenetre.mainloop()
