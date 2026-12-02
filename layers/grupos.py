from typing import Any, Optional
from urllib.parse import quote

from qgis.core import QgsLayerTreeGroup, QgsMapLayer, QgsProject

from ..config import NODE_ID_PROPERTY
from ..model.tree import clean_label, iter_leaves, layer_key, node_cql
from .filtros import combinar, cql_municipio
from .proyecto import GRUPO_PROPERTY, quitar_grupos_vacios
from .wms import crear_wms_layer

CQL_MAXIMO: int = 3000


def hojas_de(node: dict[str, Any]) -> list[dict[str, Any]]:
    if node.get('wmsConfig'):
        return [node]
    return list(iter_leaves(node.get('children') or []))


def es_grupo(node: Optional[dict[str, Any]]) -> bool:
    if not isinstance(node, dict) or node.get('wmsConfig'):
        return False
    return len(hojas_de(node)) > 1


def capas_de_grupo(node_id: str) -> list[QgsMapLayer]:
    if not node_id:
        return []
    return [capa for capa in QgsProject.instance().mapLayers().values()
            if str(capa.customProperty(GRUPO_PROPERTY) or '') == node_id]


def quitar_grupo(node_id: str) -> int:
    project = QgsProject.instance()
    capas = capas_de_grupo(node_id)
    for capa in capas:
        project.removeMapLayer(capa.id())

    quitar_grupos_vacios()
    return len(capas)


def por_tabla(hojas: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    tablas: dict[str, list[dict[str, Any]]] = {}
    for hoja in hojas:
        clave = layer_key(hoja) or ''
        if clave:
            tablas.setdefault(clave, []).append(hoja)
    return tablas


def cql_de_tabla(hojas: list[dict[str, Any]]) -> tuple[str, str]:
    filtros = [node_cql(hoja) for hoja in hojas]
    if not all(filtros):
        return '', ''

    unicos: list[str] = []
    for filtro in filtros:
        if filtro not in unicos:
            unicos.append(filtro)

    if len(unicos) == 1:
        return unicos[0], ''

    combinado = ' OR '.join(f'({filtro})' for filtro in unicos)
    if len(quote(combinado, safe='')) > CQL_MAXIMO:
        return '', 'el filtro combinado es demasiado largo'
    return combinado, ''


def _nombre(hojas: list[dict[str, Any]], etiqueta_grupo: str) -> str:
    if len(hojas) == 1:
        return clean_label(hojas[0].get('label') or '')
    return etiqueta_grupo


def add_group_layers(node: dict[str, Any], modo: Optional[str] = None,
                     completa: bool = False, municipios: Optional[list[str]] = None,
                     catalogo: Optional[list[dict[str, Any]]] = None,
                     caja: Optional[tuple[float, float, float, float]] = None,
                     ) -> tuple[int, str, str]:
    hojas = hojas_de(node)
    tablas = por_tabla(hojas)
    if not tablas:
        return 0, 'Ese grupo no tiene capas publicadas.', ''

    etiqueta = clean_label(node.get('label') or 'Grupo')
    project = QgsProject.instance()
    destino: Optional[QgsLayerTreeGroup] = None

    agregadas = 0
    fallo = ''
    completas: list[str] = []
    for hojas_tabla in tablas.values():
        nombre = _nombre(hojas_tabla, etiqueta)
        cql, motivo = ('', '') if completa else cql_de_tabla(hojas_tabla)
        cql = combinar(cql, cql_municipio(hojas_tabla[0], municipios or [], catalogo or [], caja))
        capa, razon = crear_wms_layer(hojas_tabla[0], cql, None, modo, nombre)
        if capa is None:
            fallo = razon
            continue
        if motivo:
            completas.append(f'«{nombre}» ({motivo})')
        if len(hojas_tabla) > 1:
            capa.removeCustomProperty(NODE_ID_PROPERTY)
        capa.setCustomProperty(GRUPO_PROPERTY, str(node.get('id') or ''))
        if destino is None:
            raiz = project.layerTreeRoot()
            destino = raiz.insertGroup(0, etiqueta) if len(tablas) > 1 else raiz
        project.addMapLayer(capa, False)
        destino.insertLayer(0, capa)
        agregadas += 1

    if agregadas == 0:
        return 0, fallo or f'No se pudo agregar «{etiqueta}».', ''
    aviso = ('Se trajo la tabla completa de ' + ', '.join(completas) + '.') if completas else ''
    return agregadas, '', aviso
