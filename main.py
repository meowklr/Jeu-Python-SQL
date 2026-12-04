import os
import sqlite3

from ui.affichage import Affichage
from core.game_classes import Game, Player, Vague
from ui.vues import OPTIONS_ECRAN_TITRE, VueEcranTitre


def main():
    db_path = os.getenv("SQLITE_DB_PATH", "game_db.sqlite")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    game = Game(Player("Joueur", 0, [], []), conn, Vague(1, [], conn))

    try:
        with Affichage.console.screen():
            while True:
                choix = Affichage.display_vue(
                    VueEcranTitre(), len(OPTIONS_ECRAN_TITRE))
                quitter = False
                if choix == 0:
                    quitter = game.LaunchGame()
                elif choix == 1:
                    quitter = game.LoadGame()
                elif choix == 2:
                    game.ShowLeaderboard()
                elif choix == 3 or choix is None:
                    quitter = True
                if quitter:
                    game.Exit()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
