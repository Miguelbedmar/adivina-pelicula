
import customtkinter as ctk
from typing import Union


class ScoresView(ctk.CTkFrame):
    def __init__(self, parent:Union[ ctk.CTk,ctk.CTkFrame ],controller,**kwargs):
        super().__init__(parent, **kwargs)

        self._set_appearance_mode("dark")

        self.font_categoria = ctk.CTkFont(family="Display", size=23, weight="normal")

        self.controller = controller

