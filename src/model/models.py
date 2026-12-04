from dataclasses import dataclass


@dataclass
class Pelicula:
    id: int
    titulo: str
    tipo: str
    genero: str
    anio: int
    pista: list[str]

    @classmethod
    def from_dict(cls, fila: dict) -> "pelicula":
        raw_pista = fila.get("pista") or fila.get("pistas") or ""

        if isinstance(raw_pista, str):
            pista_validada = [p.strip() for p in raw_pista.split("|") if p.strip()]
        else:
            pista_validada = list(raw_pista)

        return cls(
            id=int(fila["id"]),
            titulo=str(fila["titulo"]).strip(),
            tipo=str(fila["tipo"]).strip(),
            genero=str(fila["genero"]).strip(),
            anio=int(fila["anio"]),
            pista=pista_validada,
        )


@dataclass
class Puntuacion:
    jugador: str
    pelicula: str
    puntos: int
    fecha: str

    @classmethod
    def from_dict(cls, fila: dict) -> "Puntuacion":
        return cls(
            jugador=str(fila["jugador"]).strip(),
            pelicula=str(fila["pelicula"]).strip(),
            puntos=int(fila["puntos"]),
            fecha=str(fila["fecha"]).strip(),
        )
