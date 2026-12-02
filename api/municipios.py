import json
from typing import Any, Optional

from qgis.core import QgsFeedback

from ..almacen import carpeta_del_servidor
from ..config import MODO_IIEG, MUNICIPIOS_CACHE_FILE
from .cache import read_cache, write_cache
from .errores import MapaLabCancelado, MapaLabError

Caja = tuple[float, float, float, float]


def _puntos(coordenadas: Any) -> list[tuple[float, float]]:
    if not isinstance(coordenadas, list) or not coordenadas:
        return []
    if isinstance(coordenadas[0], (int, float)):
        return [(float(coordenadas[0]), float(coordenadas[1]))]
    return [punto for parte in coordenadas for punto in _puntos(parte)]


def _caja(geometria: Any) -> Optional[Caja]:
    puntos = _puntos((geometria or {}).get('coordinates') if isinstance(geometria, dict) else None)
    if not puntos:
        return None
    xs, ys = [p[0] for p in puntos], [p[1] for p in puntos]
    return min(xs), min(ys), max(xs), max(ys)


def _clave_bbox(fuente: str, claves: list[str]) -> tuple[str, ...]:
    return (fuente, *sorted(claves))


def _items_municipios(payload: Any) -> list[dict[str, Any]]:
    if not isinstance(payload, dict):
        return []
    return [item for item in payload.get('items') or [] if isinstance(item, dict)]


def _parse_municipios(texto: Optional[str]) -> Optional[list[dict[str, Any]]]:
    if not texto:
        return None
    try:
        items = json.loads(texto)
    except ValueError:
        return None
    return [item for item in items if isinstance(item, dict)] if isinstance(items, list) else None


class MunicipiosMixin:

    municipios: list[dict[str, Any]]
    cajas: dict[str, Caja]
    bboxes: dict[tuple[str, ...], Caja]
    fuente: str
    aviso_municipios: str

    def fetch_municipios(self, fuente: str = MODO_IIEG,
                         feedback: Optional[QgsFeedback] = None) -> list[dict[str, Any]]:
        carpeta = carpeta_del_servidor()
        nombre = MUNICIPIOS_CACHE_FILE.format(fuente=fuente)
        try:
            payload = self._get_json('/municipios/', {'source': fuente}, feedback=feedback)
        except MapaLabCancelado:
            raise
        except MapaLabError:
            guardado = _parse_municipios(read_cache(carpeta, nombre))
            if guardado is None:
                raise
            return guardado
        items = _items_municipios(payload)
        if items:
            write_cache(carpeta, nombre, json.dumps(items).encode('utf-8'))
        return items

    def fetch_cajas(self, fuente: str = MODO_IIEG,
                    feedback: Optional[QgsFeedback] = None) -> dict[str, Caja]:
        payload = self._get_json('/municipios/siluetas', {'source': fuente}, feedback=feedback)
        municipios = payload.get('municipios') if isinstance(payload, dict) else None
        cajas: dict[str, Caja] = {}
        for municipio in municipios if isinstance(municipios, list) else []:
            caja = _caja(municipio.get('geometry')) if isinstance(municipio, dict) else None
            if caja is not None:
                cajas[str(municipio.get('clave'))] = caja
        return cajas

    def cargar_municipios(self, fuente: str = MODO_IIEG,
                          feedback: Optional[QgsFeedback] = None) -> str:
        fallos: list[str] = []
        try:
            self.municipios = self.fetch_municipios(fuente, feedback)
        except MapaLabCancelado:
            raise
        except MapaLabError as exc:
            self.municipios = []
            fallos.append(f'la lista de municipios ({exc})')
        try:
            self.cajas = self.fetch_cajas(fuente, feedback)
        except MapaLabCancelado:
            raise
        except MapaLabError as exc:
            self.cajas = {}
            fallos.append(f'los contornos para acercar el mapa ({exc})')
        self.fuente = fuente
        self.aviso_municipios = ('No se pudo cargar ' + ' ni '.join(fallos)
                                 + '. Recarga el catálogo para reintentar.') if fallos else ''
        return self.aviso_municipios

    def bbox_de(self, claves: list[str], fuente: Optional[str] = None) -> Optional[Caja]:
        return self.bboxes.get(_clave_bbox(fuente or self.fuente, claves)) if claves else None

    def fetch_bbox(self, claves: list[str], feedback: Optional[QgsFeedback] = None,
                   fuente: Optional[str] = None) -> Caja:
        fuente = fuente or self.fuente
        payload = self._get_json(
            '/municipios/geometries',
            {'source': fuente, 'claves': ','.join(claves)}, feedback=feedback)
        caja = payload.get('unionBbox') if isinstance(payload, dict) else None
        if not isinstance(caja, list) or len(caja) != 4:
            raise MapaLabError('El servidor no devolvió la caja de los municipios elegidos.')
        try:
            valores = tuple(float(valor) for valor in caja)
        except (TypeError, ValueError) as exc:
            raise MapaLabError('La caja de los municipios elegidos no es numérica.') from exc
        self.bboxes[_clave_bbox(fuente, claves)] = valores
        return valores
