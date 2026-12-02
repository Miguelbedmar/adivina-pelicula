import os

""""CONSTANTES DE LAS DIFERENTES RUTAS"""
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.dirname(os.path.abspath(__file__))



"""RUTA DE ASSETS Y DATA"""
ASSETS_DIR = os.path.normpath(os.path.join(BASE_DIR , "assets"))
DATA_DIR =os.path.normpath(os.path.join(BASE_DIR,  "data"))

# FONTS
FONT_BOND_PATH = os.path.join(ASSETS_DIR,"Boldonse-Regular.ttf")
FONT_REGULAR_PATH = os.path.join(ASSETS_DIR ,"Shojumaru-Regular.ttf")

#IMAGENES
DEFAULT_IMAGE_PATH = os.path.join(ASSETS_DIR, "pista-juego-pelicula.png")
BG_IMAGE_PATH = os.path.join(ASSETS_DIR, "Fondo-juego-pelicula.avif")

# FICHERO CSV
MOVIE_FILE_PATH=os.path.join(DATA_DIR ,"peliculas_adivinanza.csv")



#REGLAS PUNTOS
INITIAL_POINTS = 30
COST_POINTS = 5
