import os.path

import customtkinter as ctk
from customtkinter.windows.widgets.font import font_manager

from game_view import GameView
from scores_vie import ScoresView

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title = "Adivinar pelicula"
        self.geometry("900x600")
        self._set_appearance_mode("dark")
        self.minsize(800, 600)


    def configurar_font(self):
        ruta_font_principal = os.path.dirname(os.path.abspath(__file__))
        ruta_font_bold= os.path.join(ruta_font_principal, "../../assets/Boldonse-Regular.ttf")
