from dataclasses import dataclass, field


@dataclass
class Pelicula:
    id: int
    titulo: str
    tipo: str
    genero: str
    anio: int
    pistas: list[str] = field(default_factory=list)

    @property
    def total_pista(self) -> int:
        return len(self.pistas)

    @classmethod
    def from_dict(cls, fila: dict) -> "Pelicula":
        raw_pista = fila.get("pista") or fila.get("pistas") or ""

        if isinstance(raw_pista, str):
            pistas_validada = [p.strip() for p in raw_pista.split("|") if p.strip()]
        else:
            pistas_validada = list(raw_pista)

        return cls(
            id=int(fila["id"]),
            titulo=str(fila["titulo"]).strip(),
            tipo=str(fila["tipo"]).strip(),
            genero=str(fila["genero"]).strip(),
            anio=int(fila["anio"]) if fila.get("anio") else 0,
            pistas=pistas_validada,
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
