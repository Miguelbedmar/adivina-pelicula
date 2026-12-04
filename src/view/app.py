import os.path
import customtkinter as ctk
from customtkinter import CTkFrame
from customtkinter.windows.widgets.font import font_manager
from config import FONT_DIS_PATH, FONT_BOND_PATH
from view.game_view import GameView
from view.scores_view import ScoresView

class App(ctk.CTk):
    contenedor: CTkFrame

    def __init__(self):
        ctk.set_appearance_mode("dark")
        super().__init__()
        self.title("ADIVINAR_PELICULA")
        self.geometry("1080x700")
        self.minsize(1000 , 600)
        self.configurar_font()
        # Generamos un único contenedor para GameView y ScoresView
        self.contenedor = ctk.CTkFrame(self, fg_color="transparent")
        self.contenedor.pack(fill="both", expand=True)

        self.contenedor.grid_rowconfigure(0, weight=1)
        self.contenedor.grid_columnconfigure(0, weight=1)

        self.vista = {}

        for Vista in (GameView, ScoresView):
            nombre_vista = Vista.__name__
            frame = Vista(
                parent=self.contenedor,
                controller=self
            )
            self.vista[nombre_vista] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar_vista("GameView")


    def configurar_font(self):
        if FONT_BOND_PATH.exists():
            font_manager.FontManager.load_font(str(FONT_BOND_PATH))

        if FONT_DIS_PATH.exists():
            font_manager.FontManager.load_font(str(FONT_DIS_PATH))

    def mostrar_vista(self,nombre_vista):
       """ Segun la ventana solicitada la traera al frente y ocultara la ventana existente """
       vista = self.vista[nombre_vista]
       vista.tkraise()


