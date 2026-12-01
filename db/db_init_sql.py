"""Initialise et peuple la base SQLite depuis db/schema.sql et db/seed.sql.

Exemples :
    python -m db.db_init_sql                # Crée et peuple game_db.sqlite
    python -m db.db_init_sql --db game.db   # Chemin SQLite personnalisé
"""
import argparse
import os
import sqlite3
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = DB_DIR.parent
DEFAULT_SCHEMA_PATH = DB_DIR / "schema.sql"
DEFAULT_SEED_PATH = DB_DIR / "seed.sql"
DEFAULT_DB_PATH = PROJECT_ROOT / "game_db.sqlite"

TABLES = [
    "Rarities",
    "Difficulties",
    "Characters",
    "Monstres",
    "Vagues",
    "Items",
    "Monstres_vague",
    "Monstres_dropables",
    "Item_effect",
    "Scores",
    "Saves",
    "Save_equipe",
    "Save_monsters",
    "Save_inventaire",
    "Save_equipe_equipement",
]


def init_database(db_path: Path) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(DEFAULT_SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.executescript(DEFAULT_SEED_PATH.read_text(encoding="utf-8"))
        print(f"Base SQLite initialisée ({db_path}) :")
        for table in TABLES:
            count = conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
            print(f"  {table}: {count} lignes")
    finally:
        conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialise et peuple la base SQLite depuis db/schema.sql et db/seed.sql."
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=Path(os.getenv("SQLITE_DB_PATH", str(DEFAULT_DB_PATH))),
        help="Chemin du fichier SQLite (défaut: game_db.sqlite)",
    )
    args = parser.parse_args()
    init_database(args.db)


if __name__ == "__main__":
    main()
