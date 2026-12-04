"""Couche d'accès aux données SQLite (DTO + requêtes).

Les classes de ce fichier représentent les données stockées en base.
Les classes de jeu (core/game_classes.py) sont construites à partir de ces DTO.
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from core.game_classes import Enemy, Equipable, Consumable


@dataclass
class CharacterDB:
    name: str
    hp: int
    defense: int
    attack: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"]
        )

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["CharacterDB"]:
        row = db.execute("SELECT name, hp, defense, attack FROM Characters WHERE name = ?", (name,)).fetchone()
        return cls.from_dict(row) if row else None

    @classmethod
    def find_all(cls, db) -> List["CharacterDB"]:
        rows = db.execute("SELECT * FROM Characters").fetchall()
        return [cls.from_dict(row) for row in rows]


@dataclass
class MonsterDB:
    name: str
    hp: int
    defense: int
    attack: int
    dropable: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack,
            "dropable": [item.name for item in self.dropable]
        }

    @classmethod
    def from_dict(cls, db, data: Dict) -> "MonsterDB":
        drop_rows = db.execute("SELECT i.name FROM Items i JOIN Monstres_dropables md ON md.id_item = i.id WHERE md.id_monstre = ?",(data["id"],)
        ).fetchall()
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"],
            dropable=[Item.get_from_name(db, item["name"]) for item in drop_rows]
        )

    @classmethod
    def find_all(cls, db) -> List["MonsterDB"]:
        rows = db.execute("SELECT * FROM Monstres").fetchall()
        return [cls.from_dict(db, row) for row in rows]

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["MonsterDB"]:
        row = db.execute("SELECT id, name, hp, defense, attack FROM Monstres WHERE name = ?", (name,)).fetchone()
        if row is None:
            return None
        return cls.from_dict(db, row) if row else None

    def to_enemy(self, db, difficulty: "Difficulty") -> "Enemy":
        """Construit un ennemi de jeu avec les multiplicateurs du lap appliqués."""
        from core.game_classes import Enemy

        hp = int(self.hp * difficulty.health_multiplier)
        return Enemy(
            name=self.name,
            hp=hp,
            max_hp=hp,
            attack=int(self.attack * difficulty.attack_multiplier),
            defense=int(self.defense * difficulty.defense_multiplier),
            dropables=[item.to_game_item(db, difficulty.item_multiplier)
                       for item in self.dropable]
        )


@dataclass
class ScoreDB:
    player_name: str
    score: int

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScoreDB":
        return cls(player_name=data["player_name"], score=data["score"])

    @classmethod
    def get_leaderboard(cls, db, limit: int = 10) -> List["ScoreDB"]:
        rows = db.execute("SELECT player_name, score FROM Scores ORDER BY score DESC LIMIT ?", (limit,)).fetchall()
        return [cls.from_dict(row) for row in rows]

    def save(self, db) -> None:
        with db:
            db.execute("INSERT INTO Scores (player_name, score) VALUES (?, ?)", (self.player_name, self.score))


@dataclass
class CharacterSaveDB:
    name: str
    hp: int
    equipement: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "equipement": [item.name for item in self.equipement]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "CharacterSaveDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            equipement=[Item.get_from_name(db, item_name)
                        for item_name in data.get("equipement", [])]
        )


@dataclass
class MonsterSaveDB:
    name: str
    hp: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MonsterSaveDB":
        return cls(name=data["name"], hp=data["hp"])


@dataclass
class SaveDB:
    player_name: str
    score: int
    equipe: List[CharacterSaveDB]
    monsters: List[MonsterSaveDB]
    inventaire: List["Item"]
    vague_actuelle: int = 1

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score,
            "vague_actuelle": self.vague_actuelle,
            "equipe": [char.__dict__() for char in self.equipe],
            "monsters": [mon.__dict__() for mon in self.monsters],
            "inventaire": [item.name for item in self.inventaire]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "SaveDB":
        equipe_rows = db.execute("SELECT se.id, c.name, se.hp FROM Save_equipe se JOIN Characters c ON c.id = se.id_character WHERE se.id_save = ?", (data["id"],)).fetchall()
        equipe = []
        for eq in equipe_rows:
            equipement_rows = db.execute("SELECT i.name FROM Items i JOIN Save_equipe_equipement see ON see.id_item = i.id WHERE see.id_save_equipe = ?", (eq["id"],)).fetchall()
            equipe.append(CharacterSaveDB(
                name=eq["name"],
                hp=eq["hp"],
                equipement=[Item.get_from_name(db, item["name"]) for item in equipement_rows]
            ))
        monster_rows = db.execute("SELECT m.name, sm.hp FROM Save_monsters sm JOIN Monstres m ON m.id = sm.id_monstre WHERE sm.id_save = ?", (data["id"],)).fetchall()
        monsters = [MonsterSaveDB(name=m["name"], hp=m["hp"]) for m in monster_rows]
        inventaire_rows = db.execute("SELECT i.name FROM Items i JOIN Save_inventaire si ON si.id_item = i.id WHERE si.id_save = ?", (data["id"],)).fetchall()
        inventaire = [Item.get_from_name(db, item["name"]) for item in inventaire_rows]
        return cls(
            player_name=data["player_name"],
            score=data["score"],
            vague_actuelle=data["current_vague"],
            equipe=equipe,
            monsters=monsters,
            inventaire=inventaire
        )
    
    @classmethod
    def find_all(cls, db) -> List["SaveDB"]:
        rows = db.execute("SELECT id, player_name, score, current_vague FROM Saves ORDER BY player_name ASC").fetchall()
        return [cls.from_dict(db, row) for row in rows]

    @classmethod
    def find_by_player(cls, db, player_name: str) -> Optional["SaveDB"]:
        row = db.execute("SELECT id, player_name, score, current_vague FROM Saves WHERE player_name = ?", (player_name,)).fetchone()
        return cls.from_dict(db, row) if row else None

    def save(self, db) -> None:
        lap = VagueDB.get_lap(db, self.vague_actuelle)
        difficulty = Difficulty.get_difficulty(db, lap)
        with db:
            save_id = self._create_save_row(db)
            self._save_equipe(db, save_id)
            self._save_monsters(db, save_id, difficulty)
            self._save_inventaire(db, save_id)

    def _create_save_row(self, db) -> int:
        db.execute("DELETE FROM Saves WHERE player_name = ?", (self.player_name,))
        cur = db.execute(
            "INSERT INTO Saves (player_name, score, current_vague) VALUES (?, ?, ?)",
            (self.player_name, self.score, self.vague_actuelle)
        )
        return cur.lastrowid

    def _save_equipe(self, db, save_id: int) -> None:
        for char in self.equipe:
            self._save_character(db, save_id, char)

    @classmethod
    def _save_character(cls, db, save_id: int, char: CharacterSaveDB) -> None:
        base_char = cls._find_base_character(db, char.name)
        hp = max(0, min(char.hp, base_char["hp"]))
        cur = db.execute(
            "INSERT INTO Save_equipe (id_save, id_character, hp, max_hp, attack, defense) VALUES (?, ?, ?, ?, ?, ?)",
            (save_id, base_char["id"], hp, base_char["hp"], base_char["attack"], base_char["defense"])
        )
        cls._save_equipements(db, cur.lastrowid, char.equipement)

    @classmethod
    def _save_equipements(cls, db, save_equipe_id: int, equipements: List["Item"]) -> None:
        for item in equipements:
            item_id = cls._get_item_id(db, item.name)
            db.execute(
                "INSERT INTO Save_equipe_equipement (id_save_equipe, id_item) VALUES (?, ?)",
                (save_equipe_id, item_id)
            )

    def _save_monsters(self, db, save_id: int, difficulty: "Difficulty") -> None:
        for mon in self.monsters:
            self._save_monster(db, save_id, mon, difficulty)

    @classmethod
    def _save_monster(cls, db, save_id: int, mon: MonsterSaveDB, difficulty: "Difficulty") -> None:
        base_mon = cls._find_base_monster(db, mon.name)
        max_hp = int(base_mon["hp"] * difficulty.health_multiplier)
        attack = int(base_mon["attack"] * difficulty.attack_multiplier)
        defense = int(base_mon["defense"] * difficulty.defense_multiplier)
        hp = max(0, min(mon.hp, max_hp))
        db.execute(
            "INSERT INTO Save_monsters (id_save, id_monstre, hp, max_hp, attack, defense) VALUES (?, ?, ?, ?, ?, ?)",
            (save_id, base_mon["id"], hp, max_hp, attack, defense)
        )

    def _save_inventaire(self, db, save_id: int) -> None:
        for item in self.inventaire:
            item_id = self._get_item_id(db, item.name)
            db.execute(
                "INSERT INTO Save_inventaire (id_save, id_item) VALUES (?, ?)",
                (save_id, item_id)
            )

    @staticmethod
    def _find_base_character(db, name: str):
        row = db.execute("SELECT id, hp, attack, defense FROM Characters WHERE name = ?", (name,)).fetchone()
        if row is None:
            raise ValueError(f"Personnage inconnu : {name}")
        return row

    @staticmethod
    def _find_base_monster(db, name: str):
        row = db.execute("SELECT id, hp, attack, defense FROM Monstres WHERE name = ?", (name,)).fetchone()
        if row is None:
            row = db.execute("SELECT id, hp, attack, defense FROM Monstres WHERE name = ?", (name.rsplit(" ", 1)[0],)).fetchone()
        if row is None:
            raise ValueError(f"Monstre inconnu : {name}")
        return row

    @staticmethod
    def _get_item_id(db, name: str) -> int:
        row = db.execute("SELECT id FROM Items WHERE name = ?", (name,)).fetchone()
        if row is None:
            raise ValueError(f"Item inconnu : {name}")
        return row["id"]

    @classmethod
    def delete(cls, db, player_name: str) -> None:
        with db :
            db.execute("DELETE FROM Saves WHERE player_name = ?", (player_name,))


@dataclass
class Item:
    name: str
    item_type: str
    rarity: str
    effect: Dict[str, int]
    consumable: bool

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "effect": self.effect,
            "consumable": self.consumable
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        return cls(
            name=data["name"],
            item_type=data["item_type"],
            rarity=data["rarity"],
            effect=data["effect"],
            consumable=data["consumable"]
        )

    @classmethod
    def get_drop_rate(cls, db, rarity: str) -> float:
        rarity_record = db.execute("SELECT drop_rate FROM Rarities WHERE name = ?", (rarity,)).fetchone()
        if rarity_record is None:
            raise ValueError(f"Rareté inconnue : {rarity}")
        return float(rarity_record["drop_rate"])

    @classmethod
    def get_from_name(cls, db, name: str) -> "Item":
        item_data = db.execute("SELECT i.id, i.name, i.item_type, r.name AS rarity, i.consumable FROM Items i JOIN Rarities r ON r.id = i.id_rarity WHERE i.name = ?", (name,)).fetchone()
        if item_data is None:
            raise ValueError(f"Item inconnu : {name}")
        effect_rows = db.execute("SELECT stat, value FROM Item_effect WHERE id_item = ?", (item_data["id"],)).fetchall()
        effects = {row["stat"]: row["value"] for row in effect_rows}
        return cls(name=item_data["name"], item_type=item_data["item_type"], rarity=item_data["rarity"], effect=effects, consumable=bool(item_data["consumable"]))

    def to_game_item(self, db, item_multiplier: float = 1.0) -> "Equipable | Consumable":
        from core.game_classes import Consumable, Equipable

        item_class = Consumable if self.consumable else Equipable
        drop_rate = min(1.0, Item.get_drop_rate(
            db, self.rarity) * item_multiplier)
        return item_class(
            name=self.name,
            item_type=self.item_type,
            stats=dict(self.effect),
            drop_rate=drop_rate,
            rarity=self.rarity
        )


@dataclass
class VagueDB:
    start_number: int
    end_number: int
    monsters: List[MonsterDB]

    def __dict__(self):
        return {
            "start_number": self.start_number,
            "end_number": self.end_number,
            "monsters": [mon.__dict__() for mon in self.monsters]
        }

    @classmethod
    def find_wave_number(cls, db, vague_actuelle: int) -> int:
        """Ramène le numéro de vague dans [1, max_wave] (les vagues bouclent à chaque lap)."""
        max_wave = cls._get_max_wave(db)
        return (vague_actuelle - 1) % max_wave + 1

    @classmethod
    def get_lap(cls, db, vague_actuelle: int) -> int:
        return (vague_actuelle - 1) // cls._get_max_wave(db) + 1

    @classmethod
    def get_wave(cls, db, vague_bornee: int) -> Dict[str, Any]:
        wave = db.execute("SELECT id, start_number, end_number FROM Vagues WHERE start_number <= ? AND end_number >= ? LIMIT 1", (vague_bornee, vague_bornee)).fetchone()
        if wave is None:
            raise ValueError(f"Aucune vague trouvée pour le numéro {vague_bornee}")
        return dict(wave)

    @classmethod
    def get_enemies(cls, db, vague_bornee: int, lap: int) -> List["Enemy"]:
        wave = cls.get_wave(db, vague_bornee)
        difficulty = Difficulty.get_difficulty(db, lap)
        monster_rows = db.execute("SELECT m.id, m.name, m.hp, m.defense, m.attack FROM Monstres m JOIN Monstres_vague vm ON vm.id_monstre = m.id WHERE vm.id_vague = ? ", (wave["id"],)).fetchall()
        possible_monsters = [MonsterDB.from_dict(db, mon) for mon in monster_rows]
        return [mon.to_enemy(db, difficulty) for mon in possible_monsters]

    @classmethod
    def _get_max_wave(cls, db) -> int:
        row = db.execute("SELECT MAX (end_number) as max_wave FROM Vagues").fetchone()
        if row is None or row["max_wave"] is None:
            raise ValueError(
                "Impossible de déterminer le nombre maximum de vagues")
        return int(row["max_wave"])


@dataclass
class Difficulty:
    lap: int
    health_multiplier: float
    attack_multiplier: float
    defense_multiplier: float
    item_multiplier: float

    def __dict__(self):
        return {
            "lap": self.lap,
            "health_multiplier": self.health_multiplier,
            "attack_multiplier": self.attack_multiplier,
            "defense_multiplier": self.defense_multiplier,
            "item_multiplier": self.item_multiplier
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Difficulty":
        return cls(
            lap=data["lap"],
            health_multiplier=data["health_multiplier"],
            attack_multiplier=data["attack_multiplier"],
            defense_multiplier=data["defense_multiplier"],
            item_multiplier=data["item_multiplier"]
        )

    @classmethod
    def get_difficulty(cls, db, lap: int) -> "Difficulty":
        diff_record = db.execute("SELECT * FROM Difficulties WHERE lap = ?", (lap,)).fetchone()
        if diff_record is None:
            # Au-delà du dernier lap défini, on garde la difficulté maximale
            diff_record = db.execute("SELECT * FROM Difficulties ORDER BY lap DESC LIMIT 1").fetchone()
        if diff_record is None:
            raise ValueError(
                f"Impossible de trouver la difficulté pour le LAP {lap}")
        return cls.from_dict(diff_record)


@dataclass
class Rarity:
    name: str
    drop_rate: float

    def __dict__(self):
        return {
            "name": self.name,
            "drop_rate": self.drop_rate
        }
