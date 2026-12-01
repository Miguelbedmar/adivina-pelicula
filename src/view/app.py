import customtkinter as ctk

from game_view import GameView
from scores_vie import ScoresView

class App:
    def __init__(self):
        self.game = GameView()
        self.scores = ScoresView()

