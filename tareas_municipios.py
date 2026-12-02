from qgis.PyQt.QtCore import pyqtSignal
from qgis.core import QgsTask

from .api.client import MapaLabClient
from .api.errores import MapaLabCancelado, MapaLabError
from .tasks import _TareaMapaLab


class MunicipiosTask(_TareaMapaLab):

    listo = pyqtSignal()
    fallo = pyqtSignal(str)

    def __init__(self, client: MapaLabClient, fuente: str) -> None:
        super().__init__('MapaLab: municipios', QgsTask.Flag.CanCancel | QgsTask.Flag.Silent)
        self._client = client
        self._fuente = fuente

    def run(self) -> bool:
        try:
            self._error = self._client.cargar_municipios(self._fuente, self._feedback)
        except MapaLabCancelado:
            return False
        return True

    def finished(self, result: bool) -> None:
        if self.isCanceled():
            return
        if self._error:
            self.fallo.emit(self._error)
        else:
            self.listo.emit()


class BboxTask(_TareaMapaLab):

    listo = pyqtSignal()
    fallo = pyqtSignal(str)

    def __init__(self, client: MapaLabClient, claves: list[str]) -> None:
        super().__init__('MapaLab: caja de municipios',
                         QgsTask.Flag.CanCancel | QgsTask.Flag.Silent)
        self._client = client
        self._claves = list(claves)

    def run(self) -> bool:
        try:
            self._client.fetch_bbox(self._claves, self._feedback)
        except MapaLabCancelado:
            return False
        except MapaLabError as exc:
            self._error = str(exc)
            return False
        return True

    def finished(self, result: bool) -> None:
        if self.isCanceled():
            return
        if result:
            self.listo.emit()
        else:
            self.fallo.emit(f'No se pudo filtrar por municipio: {self._error}')
