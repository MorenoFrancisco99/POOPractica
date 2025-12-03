from eventos import EventosBase

class EventoArtistico(EventosBase):
    
    __nombreArtista: str
    __tipoArte: str
    __cantArtistas: int
    __costoSeguroVida: float
    __costoDerechosdeAutor: float
    
    def __init__(self, id, nombre, lugar, costoServicio, nA, tA, cA, cSV, cDA):
        super().__init__( id, nombre, lugar, costoServicio)
        self.__nombreArtista = nA
        self.__tipoArte = tA
        self.__cantArtistas = cA
        self.__costoSeguroVida = cSV
        self.__costoDerechosdeAutor = cDA

    def getCostoTotal(self):
        return self.getCostosEventoBase() + (self.__cantArtistas * self.__costoSeguroVida) + self.__costoDerechosdeAutor