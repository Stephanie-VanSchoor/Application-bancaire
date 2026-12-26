# Application Bancaire

Application de gestion de comptes bancaires en Python avec interface graphique **PySide6** et base de données **SQLite**.

## Fonctionnalités

- Création de comptes bancaires (standard, épargne, courant)
- Dépôt et retrait d'argent
- Historique des transactions
- Sauvegarde dans une base de données SQLite
- Interface graphique moderne avec PySide6

## Technologies

- Python 3
- PySide6 (interface graphique)
- SQLite (base de données)
- Pytest (tests unitaires)

## Architecture

- `banque.py` : logique métier (classes `CompteBancaire`, `CompteEpargne`, `CompteCourant`, `Banque`, `FabriqueCompte`)
- `interface.py` : interface graphique PySide6
- `test_banque.py` : tests unitaires Pytest
- `banque.db` : base de données SQLite

## Design Patterns

- **Factory** : `FabriqueCompte.creer()` centralise la création des comptes
- **Decorator** : `@log` ajoute l'affichage du nom de la méthode sans la modifier

## Installation

bash
pip install PySide6


Lancer l'application
bash

/usr/bin/python3 interface.py

Lancer les tests
bash

/usr/bin/python3 -m pytest test_banque.py -v

Auteur

Vanschoor S.











