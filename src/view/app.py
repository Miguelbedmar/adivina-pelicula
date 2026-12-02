import os.path
from config import FONT_REGULAR_PATH,FONT_BOND_PATH
import customtkinter as ctk
from customtkinter import CTkFrame
from customtkinter.windows.widgets.font import font_manager
from game_view import GameView
from scores_view import ScoresView

class App(ctk.CTk):
    contenedor: CTkFrame

    def __init__(self):
        super().__init__()
        self.title("ADIVINAR_PELICULA")
        self.geometry("900x600")
        self._set_appearance_mode("dark")
        self.minsize(800, 600)
        ctk.FontManager.load_font(FONT_BOND_PATH)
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
        ruta_font_principal = os.path.dirname(os.path.abspath(__file__))
        ruta_assets= os.path.normpath(os.path.join(ruta_font_principal, "..", ".." , "assets"))
        ruta_font_boldondse = os.path.join(ruta_assets,"Boldonse-Regular.ttf")

        font_manager.FontManager.load_font(ruta_font_boldondse)

    def mostrar_vista(self,nombre_vista):
       """ Segun la ventana solicitada la traera al frente y ocultara la ventana existente """
       vista = self.vista[nombre_vista]
       vista.tkraise()


if __name__ == "__main__":
    app = App()
    app.mainloop()