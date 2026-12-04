import sqlite3
import pandas as pd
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
                   titulo TEXT NOT NULL UNIQUE,
                    tipo TEXT NOT NULL,
                    genero TEXT NOT NULL,
                    anio INTEGER NOT NULL,
                    pista TEXT NOT NULL
                    );
                    """

        sql_historial = """CREATE TABLE IF NOT EXISTS historial_puntuacion (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jugador TEXT NOT NULL,
                pelicula_id INTEGER NOT NULL,
                puntos INTEGER NOT NULL,
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(pelicula_id) REFERENCES pelicula(id) ON DELETE CASCADE
                );
                """
        with self.connectar() as conn:
            cursor = conn.cursor()
            cursor.execute(sql_pelicula)
            cursor.execute(sql_historial)
            conn.commit()

    def cargar_csv(self):
        with self.connectar() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) AS total FROM pelicula;")
            if cursor.fetchone()["total"] > 0:
                return

            if not CSV_PATH.exists():
                print(f"[ERROR] no se encuentra el archivo {CSV_PATH}")
                return

            df = pd.read_csv(CSV_PATH, sep=";", encoding="utf-8").fillna("")
            df.columns = [col.strip().lower() for col in df.columns]

            cols_pista = sorted([c for c in df.columns if c.startswith("pista_")])
            df["pista"] = df[cols_pista].apply(
                lambda fila: " |".join(str(v).strip() for v in fila if str(v).strip()),
                axis=1
            )

            registros = [
                (
                    str(fila.get("titulo", "")).strip(),
                    str(fila.get("tipo", "pelicula")).strip(),
                    str(fila.get("genero", "")).strip(),
                    int(str(fila["anio"]).strip()) if str(fila.get("anio", "")).strip() else None,
                    str(fila.get("pista", "")).strip(),

                )
                for _, fila in df.iterrows()
                if str(fila.get("titulo", "")).strip()
            ]
            cursor.executemany(
                "INSERT INTO pelicula (titulo,tipo,genero,anio,pista) VALUES (?,?,?,?,?);",
                registros
            )
            conn.commit()
            print(f"[INFO] Las peliculas  {len(registros)} Se han cargado correctamente")

    ##
    # CONSULTAS BASE DE DATOS
    # #

    def obtener_pelicula(self,tipo:str=None)->dict | None:
        with self.connectar() as conn:
            cursor = conn.cursor()
            if tipo:
                cursor.execute(
                    "SELECT * FROM pelicula WHERE tipo=? ORDER BY RANDOM() LIMIT 1;",
                    (tipo,)
                )
                fila = cursor.fetchone()
                return dict(fila)
            else:
                cursor.execute("SELECT * FROM pelicula ORDER BY RANDOM() LIMIT 1;")
                fila = cursor.fetchone()
                return dict(fila) if fila else None




    def obtener_historial(self):
        sql = """
              SELECT h.jugador,
                     p.titulo AS pelicula,
                     h.puntos,
                     strftime('%d/%m/%Y %H:%M', h.fecha) AS fecha
              FROM historial_puntuacion h
                       INNER JOIN pelicula p ON h.pelicula_id = p.id
              ORDER BY h.puntos DESC, h.fecha DESC; \
              """
        with self.connectar() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            return [dict(fila)for fila in cursor.fetchall()]

    def guardar_puntuacion(self,jugador:str,pelicula_id:int,puntos:int):

        sql = "INSERT INTO historial_puntuacion (jugador,pelicula_id,puntos) VALUES (?,?,?);"
        with self.connectar() as conn:
            cursor = conn.cursor()
            cursor.execute(sql,(jugador,pelicula_id,puntos))
            conn.commit()
            return cursor.lastrowid


if __name__ =="__main__":
    db = Database()
    pelicula = db.crear_tablas() , db.cargar_csv()

    print(pelicula)
