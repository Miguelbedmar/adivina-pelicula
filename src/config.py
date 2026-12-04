"""
Módulo de configuración global del juego Adivina la Película.
Centraliza rutas compatibles tanto con ejecución en desarrollo como con PyInstaller,
además de las reglas de puntuación y parámetros de conexión.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# --- RESOLUCIÓN DE RUTAS (DESARROLLO VS EJECUTABLE PYINSTALLER) ---
if getattr(sys, "frozen", False):
    # Carpeta temporal interna donde PyInstaller extrae assets y el CSV inicial
    BUNDLE_DIR = Path(sys._MEIPASS)
    # Directorio real donde reside el ejecutable (para guardar la BD de forma persistente)
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BUNDLE_DIR = Path(__file__).resolve().parent.parent
    BASE_DIR = BUNDLE_DIR

# --- DIRECTORIOS PRINCIPALES ---
ASSETS_DIR = BUNDLE_DIR / "assets"
BUNDLE_DATA_DIR = BUNDLE_DIR / "data"

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# --- TIPOGRAFÍAS PERSONALIZADAS ---
FONT_BOND_PATH = ASSETS_DIR / "Boldonse-Regular.ttf"
FONT_DIS_PATH = ASSETS_DIR / "Shojumaru-Regular.ttf"

# --- RECURSOS GRÁFICOS ---
DEFAULT_IMAGE_PATH = str(ASSETS_DIR / "pista-juego-pelicula.png")
IMAGEN_DEFECTO = ASSETS_DIR / "Fondo-juego-pelicula.avif"

# --- FICHEROS DE DATOS Y PERSISTENCIA ---
# Verifica si tu clase Database usa .db o .sql para mantener tus partidas actuales
BD_PATH = DATA_DIR / "adivina_pelicula.sql"
CSV_PATH = BUNDLE_DATA_DIR / "peliculas_adivinanza.csv"

# --- REGLAS DE PUNTUACIÓN Y JUGADOR ---
INITIAL_POINTS = 30
COST_POINTS = 5
JUGADOR_DEFECTO = "Invitado"

# --- ENTORNO DE BASE DE DATOS EXTERNA (OPCIONAL / MARIADB) ---
load_dotenv(BASE_DIR / ".env")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER", "game_admin"),
    "password": os.getenv("DB_PASSWORD", "admin_arcade1"),
    "database": os.getenv("DB_NAME", "adivina_pelicula"),
    "charset": "utf8mb4",
}