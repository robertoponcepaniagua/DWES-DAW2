"""Datos y consultas de la guía de tapeo.

Sin base de datos: los datos se cargan desde un fichero JSON.
La persistencia real llega en T6.
"""

import json
import unicodedata
from pathlib import Path

RUTA_DATOS = Path(__file__).parent / "bares.json"

with RUTA_DATOS.open(encoding="utf-8") as fichero:
    BARES = json.load(fichero)


def listar_bares() -> list[dict]:
    """Devuelve la lista completa de bares."""
    return BARES


def obtener_bar(identificador: int) -> dict | None:
    """Devuelve el bar con ese identificador, o None si no existe."""
    for bar in BARES:
        if bar["id"] == identificador:
            return bar
    return None


def normalizar(texto: str) -> str:
    """Prepara el texto para comparar sin mayúsculas ni tildes."""
    letras = unicodedata.normalize("NFD", texto.casefold())
    return "".join(letra for letra in letras if not unicodedata.combining(letra))


def listar_barrios() -> list[str]:
    return sorted({bar["barrio"] for bar in BARES})


def buscar_bares(termino: str, barrio: str = "") -> list[dict]:
    """Filtra por barrio y busca el término en el nombre o la especialidad."""
    candidatos = bares_por_barrio(barrio) if barrio else listar_bares()
    if not termino:
        return candidatos
    termino = normalizar(termino)
    return [
        bar for bar in candidatos
        if termino in normalizar(bar["nombre"]) or termino in normalizar(bar["especialidad"])
    ]


def bares_por_barrio(barrio: str) -> list[dict]:
    """Devuelve los bares del barrio indicado."""
    return [bar for bar in BARES if bar["barrio"] == barrio]
