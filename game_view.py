from typing import Union

import customtkinter as ctk



class GameView(ctk.CTkFrame):
    def __init__(self, parent:Union[ ctk.CTk,ctk.CTkFrame ],controller,**kwargs):
        super().__init__(parent, **kwargs)


