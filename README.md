# Morghul's Chronicles (Version corrigée)

Jeu de combat au tour par tour en ligne de commande, développé en Python avec stockage des données dans MongoDB (et schéma + migration SQLite disponibles), correspondant à la version corrigée du projet d'études en 2ème année.

## Structure du projet

```text
projet_mongodb/
├── main.py                # Point d'entrée du jeu
├── requirements.txt       # Dépendances Python
├── core/
│   └── game_classes.py    # Logique métier (entités, combat, vagues, jeu)
├── db/
│   ├── model.py           # Couche d'accès MongoDB (DTO + requêtes)
│   ├── db_init.py         # Initialisation / seed MongoDB
│   ├── db_init_sql.py     # Création et peuplement SQLite depuis MongoDB ou seed.sql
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

- Python 3
- Une instance MongoDB accessible via la variable d'environnement `MONGO_URL`

## Installation & lancement

```bash
pip install -r requirements.txt
python -m db.db_init
python main.py
```

## Base de données SQLite

Pour créer et peupler la base SQLite (`game_db.sqlite`) depuis MongoDB :

```bash
python -m db.db_init_sql
```

Ou directement sans MongoDB à partir du script SQL (`db/seed.sql`) :

```bash
python -m db.db_init_sql --from-seed
```
