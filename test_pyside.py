from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
    QLineEdit, QPushButton
)
import banque

ma_banque = banque.Banque("Banque de Belgique")
ma_banque.charger_depuis_db()

app = QApplication([])

fenetre = QMainWindow()
fenetre.setWindowTitle("Ma Banque")
fenetre.resize(500, 400)

widget_central = QWidget()
layout = QVBoxLayout()
widget_central.setLayout(layout)
fenetre.setCentralWidget(widget_central)

titre = QLabel("Ma Banque")
layout.addWidget(titre)

tableau = QTableWidget()
tableau.setColumnCount(2)
tableau.setHorizontalHeaderLabels(["Titulaire", "Solde"])
tableau.setRowCount(len(ma_banque.comptes))

for i, compte in enumerate(ma_banque.comptes):
    tableau.setItem(i, 0, QTableWidgetItem(compte.titulaire))
    tableau.setItem(i, 1, QTableWidgetItem(f"{compte.solde} €"))

layout.addWidget(tableau)

champ_montant = QLineEdit()
champ_montant.setPlaceholderText("Montant")
layout.addWidget(champ_montant)

bouton_deposer = QPushButton("Déposer")
layout.addWidget(bouton_deposer)

bouton_retirer = QPushButton("Retirer")
layout.addWidget(bouton_retirer)


def rafraichir():
    for i, compte in enumerate(ma_banque.comptes):
        tableau.setItem(i, 0, QTableWidgetItem(compte.titulaire))
        tableau.setItem(i, 1, QTableWidgetItem(f"{compte.solde} €"))


def deposer():
    index = tableau.currentRow()
    if index < 0:
        return
    if not champ_montant.text():
        return
    compte = ma_banque.comptes[index]
    montant = float(champ_montant.text())
    compte.deposer(montant)
    rafraichir()


def retirer():
    index = tableau.currentRow()
    if index < 0:
        return
    if not champ_montant.text():
        return
    compte = ma_banque.comptes[index]
    montant = float(champ_montant.text())
    compte.retirer(montant)
    rafraichir()


bouton_deposer.clicked.connect(deposer)
bouton_retirer.clicked.connect(retirer)

fenetre.show()
app.exec()
