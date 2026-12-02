
import customtkinter as ctk
from typing import Union


class ScoresView(ctk.CTkFrame):
    def __init__(self, parent:Union[ ctk.CTk,ctk.CTkFrame ],controller,**kwargs):
        super().__init__(parent, **kwargs)

