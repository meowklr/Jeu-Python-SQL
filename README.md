# Morghul's Chronicles (Version corrigée — SQLite)

Jeu de combat au tour par tour en ligne de commande, développé en Python avec stockage des données dans SQLite, à partir de la version de code corrigé de Rayan.

## Structure du projet

```text
projet_mongodb/
├── main.py                # Point d'entrée du jeu
├── requirements.txt       # Dépendances Python (rich, readchar)
├── core/
│   └── game_classes.py    # Logique métier (entités, combat, vagues, jeu)
├── db/
│   ├── model.py           # Couche d'accès SQLite (DTO + requêtes)
│   ├── db_init_sql.py     # Création et peuplement de game_db.sqlite
│   ├── schema.sql         # Schéma relationnel SQLite
│   └── seed.sql           # Données SQL initiales
├── ui/
│   ├── affichage.py       # Gestion terminal (Rich / readchar)
│   └── vues.py            # Vues de l'interface
└── docs/
    ├── uml.md             # Diagramme de classes UML
    └── diagram.md         # Documentation et diagramme ER SQLite
```

## Prérequis

- Python 3 (le module `sqlite3` est inclus dans la bibliothèque standard)

## Installation & lancement

```bash
pip install -r requirements.txt
python -m db.db_init_sql
python main.py
```
