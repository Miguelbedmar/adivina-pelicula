from typing import Any

import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont

class GameView(ctk.CTkFrame):
    def __init__(self, master: Any, **kwargs):
        super().__init__(master, **kwargs)
