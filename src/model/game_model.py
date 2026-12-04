from typing import Any

import unicodedata

from model.models import Pelicula


class GameModel:
    PUNTOS_INICIALES: int = 30
    COSTE_PISTA: int = 5
    PENALIZACION_FALLO: int = 10

    def __init__(self, db: Any, jugador: str = "Invitado") -> None:
        self.db = db
        self.jugador: str = jugador
        self.pelicula_actual: Pelicula | None = None
        self.puntos: int = self.PUNTOS_INICIALES
        self.indice_pista: int = 0
        self.partida_activa: bool = False

    def iniciar_partida(self, tipo: str = None) -> dict:
        fila = self.db.obtener_pelicula(tipo)

        if not fila:
            raise ValueError("Error! no se encontraron  mas peliculas disponibles")

        self.pelicula_actual = Pelicula.from_dict(fila)
        self.puntos = self.PUNTOS_INICIALES
        self.indice_pista = 0
        self.partida_activa = True

        primera_pista = None
        if self.pelicula_actual.total_pista >0:
            primera_pista = self.pelicula_actual.pistas[0]
            self.indice_pista = 1

        quedan_pistas = (
                self.indice_pista < self.pelicula_actual.total_pista
                and self.puntos >= self.COSTE_PISTA
        )

        return {
            "tipo": self.pelicula_actual.tipo,
            "genero": self.pelicula_actual.genero,
            "anio": self.pelicula_actual.anio,
            "puntos": self.puntos,
            "primera_pista": primera_pista,
            "quedan_pista": quedan_pistas,
        }

    def solicitar_pista(self) -> tuple[str | None, int, bool]:
        if (
                not self.partida_activa
                or self.pelicula_actual is None
                or self.indice_pista >= self.pelicula_actual.total_pista
                or self.puntos < self.COSTE_PISTA
        ):
            return None, self.puntos, False
        self.puntos -= self.COSTE_PISTA
        pista = self.pelicula_actual.pistas[self.indice_pista]
        self.indice_pista += 1

        quedan_pistas = (
                self.indice_pista < self.pelicula_actual.total_pista
                and self.puntos >= self.COSTE_PISTA
        )

        return pista, self.puntos, quedan_pistas

    def comprobar_respuesta(self, intento: str) -> dict:
        if not self.partida_activa or self.pelicula_actual is None:
            return {
                "acierto": False,
                "partida_activa": False,
                "puntos": self.puntos,
                "titulo": self.pelicula_actual.titulo if self.pelicula_actual else "",
            }

        intento_validado = self._normalizar(intento)
        titulo_validado = self._normalizar(self.pelicula_actual.titulo)

        # VALIDACION DE RESPUESTA MODELO DEL JUGADOR CASO 1 JUGADOR ACIERTA CASO 2 JUGADOR FALLA
        if intento_validado == titulo_validado:
            self.partida_activa = False
            self.db.guardar_puntuacion(
                self.jugador, self.pelicula_actual.id, self.puntos
            )
            return {
                "acierto": True,
                "partida_activa": False,
                "puntos": self.puntos,
                "titulo": self.pelicula_actual.titulo,
            }
        self.puntos = max(0, self.puntos - self.PENALIZACION_FALLO)

        if self.puntos <= 0:
            self.partida_activa = False
            return {
                "acierto": False,
                "partida_activa": False,
                "puntos": 0,
                "titulo": self.pelicula_actual.titulo,
            }
        return {
            "acierto": False,
            "partida_activa": True,
            "puntos": self.puntos,
            "titulo": None
        }

    def obtener_historial(self) -> list[dict]:
        return self.db.obtener_historial()

    @staticmethod
    def _normalizar(texto: str) -> str:
        texto_nf = unicodedata.normalize("NFKD", texto.strip().lower())
        eliminar_tildes = "".join(
            c for c in texto_nf if  unicodedata.category(c) != "Mn"
        )
        return "".join(eliminar_tildes.split())
