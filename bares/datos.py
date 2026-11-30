"""Datos y consultas de la guía de tapeo.

Sin base de datos: los datos se cargan desde un fichero JSON.
La persistencia real llega en T6.
"""

import json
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


def buscar_bares(termino: str) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

    La comparación ignora mayúsculas y minúsculas.
    """
    termino = termino.casefold()
    resultados = []
    for bar in BARES:
        if termino in bar["nombre"].casefold():
            resultados.append(bar)
    return resultados


def bares_por_barrio(barrio: str) -> list[dict]:
    """Devuelve los bares del barrio indicado."""
    return [bar for bar in BARES if bar["barrio"] == barrio]
