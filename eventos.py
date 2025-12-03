

from abc import ABC, abstractmethod
from Lugar import Lugar


class EventosBase(ABC):
    __id: int
    __nombre: str
    __lugar: Lugar
    __costoServicios: float
    
    def __init__(self, id, nombre, lugar:Lugar, costoServicios):
        self.__id = id
        self.__nombre= nombre
        self.__lugar = lugar
        self.__costoServicios=costoServicios
    
    @abstractmethod     
    def getCostoTotal(self):
        pass
    
    def getCostosEventoBase(self):
        return self.__costoServicios + self.__lugar.getCostoAlquiler()
