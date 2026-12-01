import os
from typing import Optional

from ..almacen import escribir_atomico, leer


def read_cache(carpeta: str, name: str) -> Optional[str]:
    datos = leer(os.path.join(carpeta, name))
    if not datos:
        return None
    return datos.decode('utf-8', errors='replace')


def write_cache(carpeta: str, name: str, content: bytes) -> None:
    escribir_atomico(os.path.join(carpeta, name), content)
