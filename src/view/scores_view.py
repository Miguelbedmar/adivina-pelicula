import customtkinter as ctk
from typing import Union

class ScoresView(ctk.CTkFrame):

    def __init__(self, parent: Union[ctk.CTk, ctk.CTkFrame], controller, **kwargs):
        super().__init__(parent, **kwargs)
        self._volver = None
        self._set_appearance_mode("dark")

        self.controller = controller
        self.font_titulo = ctk.CTkFont(family="Shojumaru", size=23, weight="normal")
        self.font_cabecera_tabla = ctk.CTkFont(family="Shojumaru", size=16, weight="bold")
        self.font_fila = ctk.CTkFont(family="Shojumaru", size=14, weight="normal")

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.cabecera_frame()
        self.encabezado_tabla_scores_frame()
        self.lista_scores_frame()

    def cabecera_frame(self):
        """Realizamos la misma comprobacion  de cabecera para scores_frame"""
        if hasattr(self, "scores_frame"):
            self.scores_frame.destroy()

        self.scores_frame = ctk.CTkFrame(self, height=60)
        self.scores_frame.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="ew")
        self.scores_frame.grid_rowconfigure(0, weight=1)
        self.scores_frame.grid_columnconfigure(0, weight=1)
        self.scores_frame.grid_propagate(False)

        self.lbl_titulo = ctk.CTkLabel(
            self.scores_frame,
            text="REGISTRO DE PUNTUACIONES",
            font=self.font_titulo,
            text_color="#0580a6"
        )
        self.lbl_titulo.grid(row=0, column=0, padx=20, sticky="w")


        self.btn_volver = ctk.CTkButton(
            self.scores_frame,
            text="VOLVER",
            font=self.font_titulo,
            command=self.volver_juego
        )
        self.btn_volver.grid(row=0, column=1, padx=20, sticky="e")

    def encabezado_tabla_scores_frame(self):
        if hasattr(self, "encabezado_frame"):
            self.encabezado_frame.destroy()

        self.encabezado_frame = ctk.CTkFrame(self, height=45)
        self.encabezado_frame.grid(row=1, column=0, padx=10, pady=(5, 0), sticky="ew")
        self.encabezado_frame.grid_propagate(False)
        self.encabezado_frame.grid_rowconfigure(0, weight=1)
        self.encabezado_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="col_scores")

        columnas = ["JUGADOR", "PELICULA", "PUNTUACIONES", "FECHA"]
        for ind, texto in enumerate(columnas):
            lbl = ctk.CTkLabel(
                self.encabezado_frame,
                text=texto,
                font=self.font_cabecera_tabla,
                text_color="#0580a6"
            )
            lbl.grid(row=0, column=ind, padx=5, sticky="nsew")

    def lista_scores_frame(self):
        if hasattr(self, "lista_frame"):
            self.lista_frame.destroy()

        self.lista_frame = ctk.CTkScrollableFrame(self)
        self.lista_frame.grid(row=2, column=0, padx=10, pady=(2, 10), sticky="nsew")
        self.lista_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="col_scores")

    def cargar_puntuacion_jugador_frame(self, registros: list):
        for elemento in self.lista_frame.winfo_children():
            elemento.destroy()

        if not registros:
            lbl_vacio = ctk.CTkLabel(
                self.lista_frame,
                text="No hay partidas registradas",
                font=self.font_cabecera_tabla,
                text_color="#333333"
            )

            lbl_vacio.grid(row=0, column=0, columnspan=4, pady=40)
            return

        for i, fila in enumerate(registros):
            color_fondo = "#2b2b2b" if i % 2 == 0 else "#232323"
            valores = (
                fila.get("jugador", ""),
                fila.get("pelicula", ""),
                fila.get("puntos", 0),
                fila.get("fecha", "")
            )
            for col_ind, valor in enumerate(valores):
                lbl = ctk.CTkLabel(
                    self.lista_frame,
                    text=str(valor),
                    font=self.font_fila,
                    fg_color=color_fondo,
                    corner_radius=4,
                    height=36
                )
                lbl.grid(row=i, column=col_ind, padx=2, pady=2, sticky="nsew")

    def volver_juego(self):
        if self.controller and hasattr(self.controller, "mostrar_vista"):
            self.controller.mostrar_vista("GameView")
