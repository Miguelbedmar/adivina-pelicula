import sqlite3
import panda as pd
from config import BD_PATH, CSV_PATH, DATA_DIR


class Database:
    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)

    def connectar(self):
        """CONEXION CON LA BASE DE DATOS"""
        conn = sqlite3.connect(BD_PATH)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    # CREACION DE TABLA PELICULA Y HISTORIAL
    def crear_tablas(self):
        """CREACION DE TABLA PELICULA Y TABLA PUNTUACIONES DEL JUGADOR"""
        sql_pelicula = """CREATE TABLE IF NOT EXISTS pelicula (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   titulo TEXT NOT NULL, UNIQUE
                    tipo TEXT NOT NULL,
                    GENERO TEXT NOT NULL,
                    ANIO INTEGER NOT NULL,
                    PISTAS TEXT NOT NULL
                    );
                    """

        sql_historial = """CREATE TABLE IF NOT EXISTS historial_puntuacion (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jugador TEXT NOT NULL,
                pelicula_id INTEGER NOT NULL,
                puntos INTEGER NOT NULL,
                fecha DATETIMA DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(pelicula_id) REFERENCES pelicula(id) ON DELETE CASCADE
                );
                """
        with self.connectar() as conn:
            cursor = conn.cursor()
            cursor.execute(sql_pelicula)
            cursor.execute(sql_historial)
            conn.commit()

    def cargar_csv(self):
        pass

    ##
    # CONSULTAS BASE DE DATOS
    # #

    def obtener_pelicula(self):
        pass

    def obtener_historial(self):
        pass

    def guardar_puntuacion(self):
        pass
