import customtkinter as ctk
from typing import Union


class ScoresView(ctk.CTkFrame):

    def __init__(self, parent: Union[ctk.CTk, ctk.CTkFrame], controller, **kwargs):
        super().__init__(parent, **kwargs)

        self._set_appearance_mode("dark")

        self.controller = controller

        self.font_titulo = ctk.CTkFont(family="Display", size=23, weight="normal")
        self.font_cabecera_tabla = ctk.CTkFont(family="Display", size=16, weight="normal")
        self.font_fila = ctk.CTkFont(family="Display", size=14, weight="normal")

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)


        def cabecera_frame(self):
            """Realizamos la misma comprobacion  de cabecera para scores_frame"""
            if hasattr(self, "scores_frame"):
                self.scores_frame.destroy()

            self.scores_frame = ctk.CTkFrame(self, height=60)
            self.scores_frame.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="ew")
            self.scores_frame.grid_propagate(False)

            self.lbl_titulo = ctk.CTkLabel(
                self.scores_frame,
                text="REGISTRO DE PUNTUACIONES",
                font=self.font_titulo,
                text_color="#0580a6"
            )
            self.lbl_titulo.grid(row=0, column=0, sticky="w")

            self.btn_volver = ctk.CTkButton(
                self.scores_frame,
                text="VOLVER",
                font=self.font_titulo,
                comand=self._volver
            )
            self.btn_volver.grid(row=0, column=1, padx=20, sticke="e")

        def encabezado_tabla_scores_frame(self):
            pass

        def lista_scores_frame(self):
            pass

        def cargar_puntuacion_jugador_frame(self, registros: list):
            pass

        def volver_juego(self):
            pass
