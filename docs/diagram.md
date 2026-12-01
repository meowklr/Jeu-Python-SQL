# Untitled Diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [Monstres_vague](#monstres_vague)
	- [Monstres](#monstres)
	- [Vagues](#vagues)
	- [Characters](#characters)
	- [Difficulties](#difficulties)
	- [Items](#items)
	- [Item_effect](#item_effect)
	- [Rarities](#rarities)
	- [Monstres_dropables](#monstres_dropables)
	- [Scores](#scores)
	- [Saves](#saves)
	- [Save_equipe](#save_equipe)
	- [Save_monsters](#save_monsters)
	- [Save_inventaire](#save_inventaire)
	- [Save_equipe_equipement](#save_equipe_equipement)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** SQLite
## Table structure

### Monstres_vague

| Name           | Type    | Settings                       | References                            | Note |
| -------------- | ------- | ------------------------------ | ------------------------------------- | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement |                                       |      |
| **id_monstre** | INTEGER | null                           | fk_Monstres_vague_id_monstre_Monstres |      |
| **id_vague**   | INTEGER | null                           | fk_Monstres_vague_id_vague_Vagues     |      | 


### Monstres

| Name        | Type        | Settings                       | References | Note |
| ----------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**      | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **name**    | TEXT(65535) | null                           |            |      |
| **hp**      | INTEGER     | null                           |            |      |
| **defense** | INTEGER     | null                           |            |      |
| **attack**  | INTEGER     | null                           |            |      | 


### Vagues

| Name             | Type    | Settings                       | References | Note |
| ---------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**           | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **start_number** | INTEGER | null                           |            |      |
| **end_number**   | INTEGER | null                           |            |      | 


### Characters

| Name        | Type        | Settings                       | References | Note |
| ----------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**      | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **name**    | TEXT(65535) | null                           |            |      |
| **hp**      | INTEGER     | null                           |            |      |
| **defense** | INTEGER     | null                           |            |      |
| **attack**  | INTEGER     | null                           |            |      | 


### Difficulties

| Name                   | Type    | Settings                       | References | Note |
| ---------------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**                 | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **lap**                | INTEGER | null                           |            |      |
| **health_multiplier**  | NUMERIC | null                           |            |      |
| **attack_multiplier**  | NUMERIC | null                           |            |      |
| **defense_multiplier** | NUMERIC | null                           |            |      |
| **item_multiplier**    | NUMERIC | null                           |            |      | 


### Items

| Name           | Type        | Settings                       | References                  | Note |
| -------------- | ----------- | ------------------------------ | --------------------------- | ---- |
| **id**         | INTEGER     | 🔑 PK, not null, autoincrement |                             |      |
| **name**       | TEXT(65535) | null                           |                             |      |
| **item_type**  | TEXT(65535) | null                           |                             |      |
| **id_rarity**  | INTEGER     | null                           | fk_Items_id_rarity_Rarities |      |
| **consumable** | BOOLEAN     | null                           |                             |      | 


### Item_effect

| Name        | Type        | Settings                       | References                   | Note |
| ----------- | ----------- | ------------------------------ | ---------------------------- | ---- |
| **id**      | INTEGER     | 🔑 PK, not null, autoincrement |                              |      |
| **id_item** | INTEGER     | null                           | fk_Item_effect_id_item_Items |      |
| **stat**    | TEXT(65535) | null                           |                              |      |
| **value**   | INTEGER     | null                           |                              |      | 


### Rarities

| Name          | Type        | Settings                       | References | Note |
| ------------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**        | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **name**      | TEXT(65535) | null                           |            |      |
| **drop_rate** | NUMERIC     | null                           |            |      | 


### Monstres_dropables

| Name           | Type    | Settings                       | References                                | Note |
| -------------- | ------- | ------------------------------ | ----------------------------------------- | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement |                                           |      |
| **id_monstre** | INTEGER | null                           | fk_Monstres_dropables_id_monstre_Monstres |      |
| **id_item**    | INTEGER | null                           |                                           |      | 


### Scores

| Name            | Type        | Settings                       | References | Note |
| --------------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**          | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **player_name** | TEXT(65535) | null                           |            |      |
| **score**       | INTEGER     | null                           |            |      | 


### Saves

| Name              | Type        | Settings                       | References | Note |
| ----------------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**            | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **player_name**   | TEXT(65535) | null                           |            |      |
| **score**         | INTEGER     | null                           |            |      |
| **current_vague** | INTEGER     | null                           |            |      | 


### Save_equipe

| Name             | Type    | Settings                       | References                             | Note |
| ---------------- | ------- | ------------------------------ | -------------------------------------- | ---- |
| **id**           | INTEGER | 🔑 PK, not null, autoincrement |                                        |      |
| **id_save**      | INTEGER | null                           | fk_Save_equipe_id_save_Saves           |      |
| **id_character** | INTEGER | null                           | fk_Save_equipe_id_character_Characters |      |
| **hp**           | INTEGER | null                           |                                        |      |
| **max_hp**       | INTEGER | null                           |                                        |      |
| **attack**       | INTEGER | null                           |                                        |      |
| **defense**      | INTEGER | null                           |                                        |      | 


### Save_monsters

| Name           | Type    | Settings                       | References                           | Note |
| -------------- | ------- | ------------------------------ | ------------------------------------ | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement |                                      |      |
| **id_save**    | INTEGER | null                           | fk_Save_monsters_id_save_Saves       |      |
| **id_monstre** | INTEGER | null                           | fk_Save_monsters_id_monstre_Monstres |      |
| **hp**         | INTEGER | null                           |                                      |      |
| **max_hp**     | INTEGER | null                           |                                      |      |
| **attack**     | INTEGER | null                           |                                      |      |
| **defense**    | INTEGER | null                           |                                      |      | 


### Save_inventaire

| Name        | Type    | Settings                       | References                       | Note |
| ----------- | ------- | ------------------------------ | -------------------------------- | ---- |
| **id**      | INTEGER | 🔑 PK, not null, autoincrement |                                  |      |
| **id_save** | INTEGER | null                           | fk_Save_inventaire_id_save_Saves |      |
| **id_item** | INTEGER | null                           | fk_Save_inventaire_id_item_Items |      | 


### Save_equipe_equipement

| Name               | Type    | Settings                       | References                                           | Note |
| ------------------ | ------- | ------------------------------ | ---------------------------------------------------- | ---- |
| **id**             | INTEGER | 🔑 PK, not null, autoincrement |                                                      |      |
| **id_save_equipe** | INTEGER | null                           | fk_Save_equipe_equipement_id_save_equipe_Save_equipe |      |
| **id_item**        | INTEGER | null                           | fk_Save_equipe_equipement_id_item_Items              |      | 


## Relationships

- **Item_effect to Items**: many_to_one
- **Save_equipe to Saves**: many_to_one
- **Save_monsters to Saves**: many_to_one
- **Save_inventaire to Saves**: many_to_one
- **Save_equipe_equipement to Save_equipe**: many_to_one
- **Monstres_dropables to Monstres**: many_to_one
- **Items to Rarities**: many_to_one
- **Save_equipe to Characters**: many_to_one
- **Monstres_vague to Monstres**: many_to_one
- **Monstres_vague to Vagues**: many_to_one
- **Save_inventaire to Items**: many_to_one
- **Save_monsters to Monstres**: many_to_one
- **Save_equipe_equipement to Items**: many_to_one

## Database Diagram

```mermaid
erDiagram
	Item_effect }o--|| Items : references
	Save_equipe }o--|| Saves : references
	Save_monsters }o--|| Saves : references
	Save_inventaire }o--|| Saves : references
	Save_equipe_equipement }o--|| Save_equipe : references
	Monstres_dropables }o--|| Monstres : references
	Items }o--|| Rarities : references
	Save_equipe }o--|| Characters : references
	Monstres_vague }o--|| Monstres : references
	Monstres_vague }o--|| Vagues : references
	Save_inventaire }o--|| Items : references
	Save_monsters }o--|| Monstres : references
	Save_equipe_equipement }o--|| Items : references

	Monstres_vague {
		INTEGER id
		INTEGER id_monstre
		INTEGER id_vague
	}

	Monstres {
		INTEGER id
		TEXT(65535) name
		INTEGER hp
		INTEGER defense
		INTEGER attack
	}

	Vagues {
		INTEGER id
		INTEGER start_number
		INTEGER end_number
	}

	Characters {
		INTEGER id
		TEXT(65535) name
		INTEGER hp
		INTEGER defense
		INTEGER attack
	}

	Difficulties {
		INTEGER id
		INTEGER lap
		NUMERIC health_multiplier
		NUMERIC attack_multiplier
		NUMERIC defense_multiplier
		NUMERIC item_multiplier
	}

	Items {
		INTEGER id
		TEXT(65535) name
		TEXT(65535) item_type
		INTEGER id_rarity
		BOOLEAN consumable
	}

	Item_effect {
		INTEGER id
		INTEGER id_item
		TEXT(65535) stat
		INTEGER value
	}

	Rarities {
		INTEGER id
		TEXT(65535) name
		NUMERIC drop_rate
	}

	Monstres_dropables {
		INTEGER id
		INTEGER id_monstre
		INTEGER id_item
	}

	Scores {
		INTEGER id
		TEXT(65535) player_name
		INTEGER score
	}

	Saves {
		INTEGER id
		TEXT(65535) player_name
		INTEGER score
		INTEGER current_vague
	}

	Save_equipe {
		INTEGER id
		INTEGER id_save
		INTEGER id_character
		INTEGER hp
		INTEGER max_hp
		INTEGER attack
		INTEGER defense
	}

	Save_monsters {
		INTEGER id
		INTEGER id_save
		INTEGER id_monstre
		INTEGER hp
		INTEGER max_hp
		INTEGER attack
		INTEGER defense
	}

	Save_inventaire {
		INTEGER id
		INTEGER id_save
		INTEGER id_item
	}

	Save_equipe_equipement {
		INTEGER id
		INTEGER id_save_equipe
		INTEGER id_item
	}
```
