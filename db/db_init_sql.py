"""Initialise et peuple la base SQLite à partir de MongoDB (ou de db/seed.sql).

Exemples :
    python -m db.db_init_sql                      # Lit MongoDB (MONGO_URL / game_db) -> game_db.sqlite
    python -m db.db_init_sql --db game.db         # Chemin SQLite personnalisé
    python -m db.db_init_sql --from-seed          # Peuple directement depuis db/seed.sql sans MongoDB
"""
import argparse
import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, List

DB_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = DB_DIR.parent
DEFAULT_SCHEMA_PATH = DB_DIR / "schema.sql"
DEFAULT_SEED_PATH = DB_DIR / "seed.sql"
DEFAULT_DB_PATH = PROJECT_ROOT / "game_db.sqlite"

TABLES_DELETE_ORDER = [
    "Save_equipe_equipement",
    "Save_inventaire",
    "Save_monsters",
    "Save_equipe",
    "Saves",
    "Scores",
    "Item_effect",
    "Monstres_dropables",
    "Monstres_vague",
    "Items",
    "Vagues",
    "Monstres",
    "Characters",
    "Difficulties",
    "Rarities",
]


def init_schema(conn: sqlite3.Connection, schema_path: Path) -> None:
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.executescript(schema_path.read_text(encoding="utf-8"))


def clear_tables(conn: sqlite3.Connection) -> None:
    conn.execute("PRAGMA foreign_keys = ON;")
    for table in TABLES_DELETE_ORDER:
        conn.execute(f'DELETE FROM "{table}"')


def _resolve_difficulty(difficulties: List[Dict[str, Any]], lap: int) -> Dict[str, Any]:
    for diff in difficulties:
        if diff["lap"] == lap:
            return diff
    if not difficulties:
        raise ValueError("Aucune difficulté trouvée dans MongoDB.")
    return max(difficulties, key=lambda d: d["lap"])


def populate_from_mongodb(conn: sqlite3.Connection, mongo_url: str | None, db_name: str) -> None:
    import pymongo

    client: pymongo.MongoClient = pymongo.MongoClient(mongo_url)
    try:
        mongo_db = client[db_name]
        rarities = list(mongo_db["rarities"].find())
        difficulties = list(mongo_db["difficulty"].find())
        characters = list(mongo_db["characters"].find())
        monsters = list(mongo_db["monsters"].find())
        vagues = list(mongo_db["vagues"].find())
        items = list(mongo_db["items"].find())
        scores = list(mongo_db["scores"].find())
        saves = list(mongo_db["saves"].find())
    finally:
        client.close()

    with conn:
        clear_tables(conn)

        # 1. Rarities
        rarity_ids: Dict[str, int] = {}
        for r in rarities:
            cur = conn.execute(
                'INSERT INTO "Rarities" ("name", "drop_rate") VALUES (?, ?)',
                (r["name"], float(r["drop_rate"])),
            )
            rarity_ids[r["name"]] = cur.lastrowid

        # 2. Difficulties
        for d in difficulties:
            conn.execute(
                'INSERT INTO "Difficulties" '
                '("lap", "health_multiplier", "attack_multiplier", "defense_multiplier", "item_multiplier") '
                'VALUES (?, ?, ?, ?, ?)',
                (
                    int(d["lap"]),
                    float(d["health_multiplier"]),
                    float(d["attack_multiplier"]),
                    float(d["defense_multiplier"]),
                    float(d["item_multiplier"]),
                ),
            )

        # 3. Characters
        char_by_name: Dict[str, Dict[str, Any]] = {}
        for c in characters:
            cur = conn.execute(
                'INSERT INTO "Characters" ("name", "hp", "defense", "attack") VALUES (?, ?, ?, ?)',
                (c["name"], int(c["hp"]), int(c["defense"]), int(c["attack"])),
            )
            char_by_name[c["name"]] = {
                "id": cur.lastrowid,
                "hp": int(c["hp"]),
                "defense": int(c["defense"]),
                "attack": int(c["attack"]),
            }

        # 4. Monstres
        monster_by_name: Dict[str, Dict[str, Any]] = {}
        for m in monsters:
            cur = conn.execute(
                'INSERT INTO "Monstres" ("name", "hp", "defense", "attack") VALUES (?, ?, ?, ?)',
                (m["name"], int(m["hp"]), int(m["defense"]), int(m["attack"])),
            )
            monster_by_name[m["name"]] = {
                "id": cur.lastrowid,
                "hp": int(m["hp"]),
                "defense": int(m["defense"]),
                "attack": int(m["attack"]),
            }

        # 5. Items + Item_effect
        item_ids: Dict[str, int] = {}
        for it in items:
            rarity_name = it["rarity"]
            if rarity_name not in rarity_ids:
                raise ValueError(f"Rareté inconnue pour l'item '{it['name']}' : {rarity_name}")
            cur = conn.execute(
                'INSERT INTO "Items" ("name", "item_type", "id_rarity", "consumable") VALUES (?, ?, ?, ?)',
                (
                    it["name"],
                    it["item_type"],
                    rarity_ids[rarity_name],
                    1 if it.get("consumable") else 0,
                ),
            )
            item_id = cur.lastrowid
            item_ids[it["name"]] = item_id

            for stat, value in (it.get("effect") or {}).items():
                conn.execute(
                    'INSERT INTO "Item_effect" ("id_item", "stat", "value") VALUES (?, ?, ?)',
                    (item_id, stat, int(value)),
                )

        # 6. Monstres_dropables
        for m in monsters:
            monster_id = monster_by_name[m["name"]]["id"]
            for drop_item in m.get("dropable", []):
                item_name = drop_item["name"] if isinstance(drop_item, dict) else drop_item
                if item_name not in item_ids:
                    raise ValueError(f"Item dropable inconnu '{item_name}' pour le monstre '{m['name']}'")
                conn.execute(
                    'INSERT INTO "Monstres_dropables" ("id_monstre", "id_item") VALUES (?, ?)',
                    (monster_id, item_ids[item_name]),
                )

        # 7. Vagues + Monstres_vague
        max_wave = 1
        for v in vagues:
            start_num = int(v["start_number"])
            end_num = int(v["end_number"])
            max_wave = max(max_wave, end_num)
            cur = conn.execute(
                'INSERT INTO "Vagues" ("start_number", "end_number") VALUES (?, ?)',
                (start_num, end_num),
            )
            vague_id = cur.lastrowid
            for mon in v.get("monsters", []):
                mon_name = mon["name"] if isinstance(mon, dict) else mon
                if mon_name not in monster_by_name:
                    raise ValueError(f"Monstre inconnu '{mon_name}' dans la vague {start_num}-{end_num}")
                conn.execute(
                    'INSERT INTO "Monstres_vague" ("id_monstre", "id_vague") VALUES (?, ?)',
                    (monster_by_name[mon_name]["id"], vague_id),
                )

        # 8. Scores
        for s in scores:
            conn.execute(
                'INSERT INTO "Scores" ("player_name", "score") VALUES (?, ?)',
                (s["player_name"], int(s["score"])),
            )

        # 9. Saves + Save_equipe + Save_equipe_equipement + Save_monsters + Save_inventaire
        for save in saves:
            current_vague = int(save.get("vague_actuelle", 1))
            cur = conn.execute(
                'INSERT INTO "Saves" ("player_name", "score", "current_vague") VALUES (?, ?, ?)',
                (save["player_name"], int(save.get("score", 0)), current_vague),
            )
            save_id = cur.lastrowid

            # Équipe + équipements
            for char_save in save.get("equipe", []):
                char_name = char_save["name"]
                if char_name not in char_by_name:
                    raise ValueError(f"Personnage inconnu '{char_name}' dans la sauvegarde de '{save['player_name']}'")
                base_char = char_by_name[char_name]
                hp = max(0, min(int(char_save["hp"]), base_char["hp"]))
                cur_eq = conn.execute(
                    'INSERT INTO "Save_equipe" '
                    '("id_save", "id_character", "hp", "max_hp", "attack", "defense") '
                    'VALUES (?, ?, ?, ?, ?, ?)',
                    (
                        save_id,
                        base_char["id"],
                        hp,
                        base_char["hp"],
                        base_char["attack"],
                        base_char["defense"],
                    ),
                )
                save_equipe_id = cur_eq.lastrowid

                for equip_item in char_save.get("equipement", []):
                    item_name = equip_item["name"] if isinstance(equip_item, dict) else equip_item
                    if item_name not in item_ids:
                        raise ValueError(f"Équipement inconnu '{item_name}' pour '{char_name}'")
                    conn.execute(
                        'INSERT INTO "Save_equipe_equipement" ("id_save_equipe", "id_item") VALUES (?, ?)',
                        (save_equipe_id, item_ids[item_name]),
                    )

            # Monstres en cours de vague (multiplicateurs du lap appliqués)
            lap = (current_vague - 1) // max_wave + 1
            diff = _resolve_difficulty(difficulties, lap)
            for mon_save in save.get("monsters", []):
                mon_name = mon_save["name"]
                base_mon = monster_by_name.get(mon_name)
                if base_mon is None:
                    # Gère les doublons suffixés ("Goblin 2")
                    base_mon = monster_by_name.get(mon_name.rsplit(" ", 1)[0])
                if base_mon is None:
                    raise ValueError(f"Monstre inconnu '{mon_name}' dans la sauvegarde de '{save['player_name']}'")

                max_hp = int(base_mon["hp"] * float(diff["health_multiplier"]))
                attack = int(base_mon["attack"] * float(diff["attack_multiplier"]))
                defense = int(base_mon["defense"] * float(diff["defense_multiplier"]))
                hp = max(0, min(int(mon_save["hp"]), max_hp))

                conn.execute(
                    'INSERT INTO "Save_monsters" '
                    '("id_save", "id_monstre", "hp", "max_hp", "attack", "defense") '
                    'VALUES (?, ?, ?, ?, ?, ?)',
                    (save_id, base_mon["id"], hp, max_hp, attack, defense),
                )

            # Inventaire
            for inv_item in save.get("inventaire", []):
                item_name = inv_item["name"] if isinstance(inv_item, dict) else inv_item
                if item_name not in item_ids:
                    raise ValueError(f"Item d'inventaire inconnu '{item_name}' dans la sauvegarde de '{save['player_name']}'")
                conn.execute(
                    'INSERT INTO "Save_inventaire" ("id_save", "id_item") VALUES (?, ?)',
                    (save_id, item_ids[item_name]),
                )


def populate_from_seed(conn: sqlite3.Connection, seed_path: Path) -> None:
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.executescript(seed_path.read_text(encoding="utf-8"))


def print_summary(conn: sqlite3.Connection) -> None:
    print("SQLite database populated:")
    for table in reversed(TABLES_DELETE_ORDER):
        count = conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
        print(f"  {table}: {count} rows")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialise et peuple la base SQLite depuis MongoDB ou db/seed.sql."
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=Path(os.getenv("SQLITE_DB_PATH", str(DEFAULT_DB_PATH))),
        help="Chemin du fichier SQLite (défaut: game_db.sqlite)",
    )
    parser.add_argument(
        "--mongo-db",
        default=os.getenv("MONGO_DB_NAME", "game_db"),
        help="Nom de la base MongoDB source (défaut: game_db)",
    )
    parser.add_argument(
        "--from-seed",
        action="store_true",
        help="Peuple depuis db/seed.sql au lieu de se connecter à MongoDB",
    )
    args = parser.parse_args()

    conn = sqlite3.connect(args.db)
    try:
        init_schema(conn, DEFAULT_SCHEMA_PATH)
        if args.from_seed:
            print(f"Populating {args.db} from {DEFAULT_SEED_PATH}...")
            populate_from_seed(conn, DEFAULT_SEED_PATH)
        else:
            print(f"Migrating MongoDB ({args.mongo_db}) -> {args.db}...")
            populate_from_mongodb(conn, os.getenv("MONGO_URL"), args.mongo_db)
        print_summary(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
