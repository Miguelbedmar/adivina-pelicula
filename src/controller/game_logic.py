from typing import Any


class GameLogic:

    def __int__(self, model: Any, game_view: Any, score_view: Any, app: Any) -> None:
        self.model = model
        self.game_view = game_view
        self.score_view = score_view
        self.app = app

    def conector_principal(self)->None:
        pass
    def nueva_partida(self)->None:
        pass
    def pedir_pista(self):
        pass
    def comprobar_intento(self,envent:Any=None) -> None:
        pass

    def mostrar_historial(self)->None:
        pass

    def vovler_partida(self)->None:
        pass