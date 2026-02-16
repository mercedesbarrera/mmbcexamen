from abc import ABC,abstractmethod
from datetime import datetime
from utilidades import formatear_titulo,validar_anio

class Articulos(ABC):
    def __init__(self,*,titulo=None,anio=None,fecha_adquisicion=None,**kwargs):
        super().__init__(**kwargs)
        self.titulo=titulo
        self.anio=anio
        self.fecha_adquisicion=fecha_adquisicion


    @property
    def titulo(self):
        return self.titulo

    @titulo.setter
    def titulo(self, titulo):
        self.titulo = titulo

    @property
    def anio(self):
        return self.anio

    @anio.setter
    def anio(self, anio):
        self.anio = anio

    @property
    def fecha_adquisicion(self):
        return self.fecha_adquisicion

    @fecha_adquisicion.setter
    def fecha_adquisicion(self, fecha_adquisicion):
        self.fecha_adquisicion = fecha_adquisicion

    @abstractmethod
    def mostrar_info(self):
        pass


