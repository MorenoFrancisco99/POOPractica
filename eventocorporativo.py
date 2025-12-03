from eventos import EventosBase

class EventoCorporativo(EventosBase):
    __nombreEmpresa: str
    __tipoEvento: str
    __asistentes: int
    __costoCatering: float
    
    def __init__(self, id, nombre, lugar, costoServicio, nE, tE, a,cC):
        super().__init__(id, nombre, lugar, costoServicio)
        self.__nombreEmpresa = nE
        self.__tipoEvento = tE
        self.__asistentes = a
        self.__costoCatering = cC
        
    
    def getCostoTotal(self):
        return self.getCostosEventoBase() + (self.__asistentes * 200) + self.__costoCatering
        
        
    
    
        
    