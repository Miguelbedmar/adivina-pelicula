from typing import Any


class GameLogic:

    def __init__(self, model: Any, game_view: Any, score_view: Any, app: Any) -> None:
        self.model = model
        self.game_view = game_view
        self.score_view = score_view
        self.app = app

    def conector_principal(self) -> None:
        self.game_view.btn_pedir_pista.configure(command=self.pedir_pista)
        self.game_view.btn_comprobar.configure(command=self.comprobar_intento)
        self.game_view.btn_historial.configure(command=self.mostrar_historial)

        self.game_view.entrada_respuesta.bind("<Return>", self.comprobar_intento)

        self.score_view.btn_volver.configure(command=self.volver_partida)

    def nueva_partida(self) -> None:
        datos = self.model.iniciar_partida()

        self.game_view.reiniciar_tablero()

        if not datos:
            self.game_view.mostrar_mensaje("Error! no hay peliculas disponibles", color="red")
            self.game_view.boton_pista(True)
            return

        self.game_view.actualizar_puntos(datos["puntos"])
        categoria = datos.get("tipo", "PELICULAS").upper()
        self.game_view.lbl_categoria_etiqueta.configure(text=f"tipo: {categoria}")

        if datos.get("primera_pista"):
            self.game_view.agregar_pistas(datos["primera_pista"])

        self.game_view.boton_pista(not datos.get("quedan_pista", False))

    def pedir_pista(self):
        pista, puntos, pendiente = self.model.solicitar_pista()

        if pista is not None:
            self.game_view.agregar_pistas(pista)
            self.game_view.actualizar_puntos(puntos)

        if not pendiente:
            self.game_view.boton_pista(True)

    def comprobar_intento(self, event: Any = None) -> None:
        intento = self.game_view.obtenter_intento().strip()

        if not intento:
            return
        resultado = self.model.comprobar_respuesta(intento)

        self.game_view.actualizar_puntos(resultado["puntos"])

        if resultado["acierto"]:
            self.game_view.mostrar_mensaje(
                f"!Correcto era {resultado['titulo']}", "#00d084"
            )
            self.game_view.boton_pista(True)
            self.game_view.after(2000, self.nueva_partida)

        elif not resultado["partida_activa"]:
            self.game_view.mostrar_mensaje(
                f"Sin puntos. La respuesta era {resultado['titulo']}", "#ff595e"
            )
            self.game_view.boton_pista(True)
            self.game_view.after(2500, self.nueva_partida)
        else:
            self.game_view.mostrar_mensaje("Titulo incorrecto (-10pts)", "#ffb703")
            self.game_view.entrada_respuesta.delete(0, "end")

    def mostrar_historial(self) -> None:
        registros = self.model.obtener_historial()
        self.score_view.cargar_puntuacion_jugador_frame(registros)
        self.app.mostrar_vista("ScoresView")

    def volver_partida(self) -> None:
        self.app.mostrar_vista("GameView")
