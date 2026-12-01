PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- Nettoyage des tables (dans l'ordre inverse des dépendances)
DELETE FROM "Save_equipe_equipement";
DELETE FROM "Save_inventaire";
DELETE FROM "Save_monsters";
DELETE FROM "Save_equipe";
DELETE FROM "Saves";
DELETE FROM "Scores";
DELETE FROM "Item_effect";
DELETE FROM "Monstres_dropables";
DELETE FROM "Monstres_vague";
DELETE FROM "Items";
DELETE FROM "Vagues";
DELETE FROM "Monstres";
DELETE FROM "Characters";
DELETE FROM "Difficulties";
DELETE FROM "Rarities";

-- 1. Rarities
INSERT INTO "Rarities" ("id", "name", "drop_rate") VALUES
	(1, 'commune', 0.7),
	(2, 'rare', 0.25),
	(3, 'épique', 0.04),
	(4, 'légendaire', 0.01);

-- 2. Difficulties
INSERT INTO "Difficulties" ("id", "lap", "health_multiplier", "attack_multiplier", "defense_multiplier", "item_multiplier") VALUES
	(1, 1, 1.0, 1.0, 1.0, 1.0),
	(2, 2, 1.2, 1.1, 1.1, 1.0),
	(3, 3, 1.5, 1.3, 1.2, 1.0),
	(4, 4, 1.8, 1.5, 1.35, 1.1),
	(5, 5, 2.2, 1.8, 1.5, 1.2),
	(6, 6, 2.7, 2.1, 1.7, 1.3),
	(7, 7, 3.3, 2.5, 1.9, 1.4),
	(8, 8, 4.0, 3.0, 2.2, 1.5),
	(9, 9, 5.0, 3.6, 2.5, 1.6),
	(10, 10, 6.0, 4.2, 2.8, 1.8);

-- 3. Characters
INSERT INTO "Characters" ("id", "name", "hp", "defense", "attack") VALUES
	(1, 'Guerrier', 100, 10, 15),
	(2, 'Mage', 80, 5, 20),
	(3, 'Archer', 90, 7, 18),
	(4, 'Voleur', 85, 8, 22),
	(5, 'Paladin', 110, 12, 14),
	(6, 'Sorcier', 70, 3, 25),
	(7, 'Chevalier', 120, 15, 17),
	(8, 'Moine', 95, 9, 19),
	(9, 'Berserker', 105, 6, 23),
	(10, 'Chasseur', 100, 11, 16),
	(11, 'Druide', 90, 8, 18),
	(12, 'Nécromancien', 75, 4, 24),
	(13, 'Barde', 85, 6, 15),
	(14, 'Samouraï', 100, 10, 21),
	(15, 'Templier', 115, 14, 16);

-- 4. Monstres
INSERT INTO "Monstres" ("id", "name", "hp", "defense", "attack") VALUES
	(1, 'Goblin', 50, 5, 10),
	(2, 'Orc', 120, 8, 20),
	(3, 'Dragon', 300, 20, 35),
	(4, 'Zombie', 70, 6, 12),
	(5, 'Troll', 200, 15, 25),
	(6, 'Spectre', 100, 10, 18),
	(7, 'Golem', 250, 25, 30),
	(8, 'Vampire', 150, 12, 22),
	(9, 'Loup-Garou', 180, 18, 28),
	(10, 'Squelette', 90, 7, 15),
	(11, 'Araignée géante', 80, 6, 14),
	(12, 'Minotaure', 220, 16, 27),
	(13, 'Liche', 200, 14, 32),
	(14, 'Hydre', 280, 19, 33),
	(15, 'Gargouille', 160, 22, 20);

-- 5. Vagues
INSERT INTO "Vagues" ("id", "start_number", "end_number") VALUES
	(1, 1, 5),
	(2, 6, 10),
	(3, 11, 15),
	(4, 16, 20),
	(5, 21, 25),
	(6, 26, 30);

-- 6. Items
INSERT INTO "Items" ("id", "name", "item_type", "id_rarity", "consumable") VALUES
	(1, 'Potion de soin', 'consommable', 1, 1),
	(2, 'Épée en fer rouillée', 'arme', 1, 0),
	(3, 'Bouclier en bois', 'armure', 1, 0),
	(4, 'Anneau magique', 'accessoire', 2, 0),
	(5, 'Bouclier en acier', 'armure', 2, 0),
	(6, 'Arc long', 'arme', 2, 0),
	(7, 'Dague empoisonnée', 'arme', 3, 0),
	(8, 'Bouclier en mithril', 'armure', 3, 0),
	(9, 'Excalibur', 'arme', 4, 0),
	(10, 'Cape d''invisibilité', 'armure', 3, 0),
	(11, 'Bottes de vitesse', 'armure', 2, 0),
	(12, 'Lame Vorpaline', 'arme', 4, 0),
	(13, 'Grande potion de soin', 'consommable', 2, 1),
	(14, 'Élixir de force', 'consommable', 2, 1),
	(15, 'Hache de guerre', 'arme', 2, 0),
	(16, 'Casque en fer', 'armure', 1, 0),
	(17, 'Amulette du dragon', 'accessoire', 3, 0),
	(18, 'Bâton de l''archimage', 'arme', 4, 0);

-- 7. Item_effect
INSERT INTO "Item_effect" ("id_item", "stat", "value") VALUES
	(1, 'hp', 50),
	(2, 'attack', 5),
	(3, 'defense', 3),
	(4, 'attack', 10),
	(4, 'defense', 5),
	(5, 'defense', 10),
	(6, 'attack', 12),
	(7, 'attack', 20),
	(8, 'defense', 20),
	(9, 'attack', 150),
	(9, 'defense', -50),
	(10, 'defense', 20),
	(11, 'defense', 5),
	(11, 'attack', 5),
	(12, 'attack', 200),
	(12, 'defense', -500),
	(13, 'hp', 150),
	(14, 'attack', 10),
	(15, 'attack', 15),
	(16, 'defense', 4),
	(17, 'attack', 15),
	(17, 'defense', 15),
	(18, 'attack', 120),
	(18, 'hp', 50);

-- 8. Monstres_vague
INSERT INTO "Monstres_vague" ("id_monstre", "id_vague") VALUES
	(1, 1),
	(2, 1),
	(4, 2),
	(10, 2),
	(5, 3),
	(6, 3),
	(7, 4),
	(8, 4),
	(9, 5),
	(3, 6);

-- 9. Monstres_dropables
INSERT INTO "Monstres_dropables" ("id_monstre", "id_item") VALUES
	(1, 1),
	(1, 2),
	(2, 2),
	(2, 3),
	(3, 3),
	(3, 9),
	(3, 12),
	(4, 1),
	(4, 3),
	(5, 2),
	(5, 5),
	(6, 4),
	(6, 10),
	(7, 5),
	(7, 8),
	(8, 6),
	(8, 7),
	(9, 7),
	(9, 11),
	(10, 1),
	(10, 2),
	(11, 1),
	(11, 16),
	(12, 15),
	(12, 13),
	(13, 14),
	(13, 18),
	(14, 17),
	(14, 9),
	(15, 5),
	(15, 16);

-- 10. Scores
INSERT INTO "Scores" ("id", "player_name", "score") VALUES
	(1, 'Player1', 100),
	(2, 'Player2', 200),
	(3, 'Player3', 150);

-- 11. Saves
INSERT INTO "Saves" ("id", "player_name", "score", "current_vague") VALUES
	(1, 'Player1', 100, 1),
	(2, 'Player2', 200, 1),
	(3, 'Player3', 150, 1);

-- 12. Save_equipe
INSERT INTO "Save_equipe" ("id", "id_save", "id_character", "hp", "max_hp", "attack", "defense") VALUES
	(1, 1, 1, 100, 100, 15, 10),
	(2, 1, 2, 80, 80, 20, 5),
	(3, 1, 3, 90, 90, 18, 7),
	(4, 2, 5, 110, 110, 14, 12),
	(5, 2, 6, 60, 70, 25, 3),
	(6, 2, 4, 85, 85, 22, 8),
	(7, 3, 7, 120, 120, 17, 15),
	(8, 3, 11, 90, 90, 18, 8);

-- 13. Save_equipe_equipement
INSERT INTO "Save_equipe_equipement" ("id_save_equipe", "id_item") VALUES
	(1, 2),
	(1, 3),
	(2, 4),
	(3, 6),
	(4, 5),
	(5, 17),
	(6, 7),
	(7, 8),
	(7, 16),
	(8, 11);

-- 14. Save_monsters
INSERT INTO "Save_monsters" ("id_save", "id_monstre", "hp", "max_hp", "attack", "defense") VALUES
	(1, 1, 50, 50, 10, 5),
	(1, 2, 120, 120, 20, 8),
	(2, 5, 150, 200, 25, 15),
	(2, 6, 100, 100, 18, 10),
	(3, 4, 70, 70, 12, 6),
	(3, 10, 45, 90, 15, 7);

-- 15. Save_inventaire
INSERT INTO "Save_inventaire" ("id_save", "id_item") VALUES
	(1, 1),
	(1, 1),
	(2, 13),
	(2, 14),
	(3, 1);

COMMIT;
