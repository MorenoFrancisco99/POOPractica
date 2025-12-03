class Lugar():
    __nombre: str
    __direccion: str
    __capacidad: int
    __costoAlquiler:float
    __eventosAsginados: list
    
    def __init__(self, nombre,direccion,capacidad,costoAlquiler):
        self.__nombre =  nombre
        self.__direccion = direccion
        self.__capacidad= capacidad
        self.__costoAlquiler = costoAlquiler
        self.__eventosAsginados = []
        
        
    def getCostoAlquiler(self):
        return self.__costoAlquiler()