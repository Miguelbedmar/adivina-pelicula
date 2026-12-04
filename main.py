import sys
from pathlib import Path

from controller.game_logic import GameLogic
from database import Database
from model.game_model import GameModel
from view.app import App



def iniciar_juego():
    db = Database()
    db.crear_tablas()
    db.cargar_csv()

    app = App()

    game_view = app.vista['GameView']
    score_view = app.vista['ScoresView']

    jugador = game_view.nombre_jugador()
    game_view.jugador = jugador
    game_view.actualizar_nombre_jugador()

    model = GameModel(db=db, jugador=jugador)

    controller = GameLogic(
        model=model,
        game_view=game_view,
        score_view=score_view,
        app=app,
    )

    controller.conector_principal()
    controller.nueva_partida()
    app.mainloop()


if __name__ == '__main__':
    iniciar_juego()
