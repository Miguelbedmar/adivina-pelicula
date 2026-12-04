import os
from pathlib import Path
from dotenv import load_dotenv

""""CONSTANTES DE LAS DIFERENTES RUTAS"""
BASE_DIR = Path(__file__).resolve().parent.parent

"""RUTA DE ASSETS Y DATA"""
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"

# FONTS
FONT_BOND_PATH = ASSETS_DIR / "Boldonse-Regular.ttf"
FONT_DIS_PATH = ASSETS_DIR / "Shojumaru-Regular.ttf"

# IMAGENES
DEFAULT_IMAGE_PATH = os.path.join(ASSETS_DIR, "pista-juego-pelicula.png")
BG_IMAGE_PATH = os.path.join(ASSETS_DIR, "Fondo-juego-pelicula.avif")
# FICHERO CSV
BD_PATH=DATA_DIR / "adivina_pelicula.sql"
CSV_PATH = DATA_DIR / "peliculas_adivinanza.csv"
IMAGEN_DEFECTO = ASSETS_DIR / "Fondo-juego-pelicula.avif"
load_dotenv(BASE_DIR / ".env")

# REGLAS PUNTOS
INITIAL_POINTS = 30
COST_POINTS = 5
JUGADOR_DEFECTO = "invitado"

"""ETORNO BASE DE DATOS"""
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER", "game_admin"),
    "password": os.getenv("DB_PASSWORD", "admin_arcade1"),
    "database": os.getenv("DB_NAME", "adivina_pelicula"),
    "charset": "utf8mb4",
}

