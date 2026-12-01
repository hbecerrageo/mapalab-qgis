from typing import Any, Callable

from ..api.client import MapaLabClient
from ..layers.zoom import acercar_a_municipios
from ..tareas_municipios import MunicipiosTask
from ..tasks import Coordinador

CLAVE_TAREA: str = 'municipios'

SIN_CONEXION: str = 'Sin conexión con el servidor: se muestra el último catálogo guardado.'

SIN_CONTORNOS: str = 'No se pudo acercar el mapa: faltan los contornos de los municipios.'


class ControlMunicipios:

    def __init__(self, iface: Any, client: MapaLabClient, tareas: Coordinador,
                 mensaje: Callable[[str], None], al_cargar: Callable[[], None],
                 ocupado: Callable[[], int]) -> None:
        self._iface = iface
        self._client = client
        self._tareas = tareas
        self._mensaje = mensaje
        self._al_cargar = al_cargar
        self._ocupado = ocupado

    def aviso_catalogo(self, desde_cache: bool) -> str:
        partes = (SIN_CONEXION if desde_cache else '', self._client.aviso_municipios)
        return ' '.join(parte for parte in partes if parte)

    def recargar_si_cambia(self, modo: str, aplicado: bool) -> None:
        if aplicado and modo != self._client.fuente:
            self.recargar(modo)

    def recargar(self, modo: str) -> None:
        self._tareas.cancelar(CLAVE_TAREA)
        self._tareas.lanzar(CLAVE_TAREA, MunicipiosTask(self._client, modo),
                            self._al_cargar, self._fallo)

    def _fallo(self, detalle: str) -> None:
        self._al_cargar()
        self._mensaje(detalle)

    def acercar(self, claves: list[str]) -> bool:
        if acercar_a_municipios(self._iface.mapCanvas(), self._client.cajas, claves,
                                self._ocupado()):
            return True
        self._mensaje(SIN_CONTORNOS)
        return False
