from abc import ABC, abstractmethod
from datetime import date

class Prestable(ABC):
    N_dias_maximo=31
    def __init__(self,*,prestado=False,numero_usuario=None,fecha_prestamo,**kwargs):
        super().__init__(**kwargs)
        self.prestado=prestado
        self.numero_usuario=numero_usuario
        self.fecha_prestamo=fecha_prestamo


    @property
    def prestado(self):
        return self.prestado

    @prestado.setter
    def prestado(self, prestado):
        if prestado is False:
            raise ValueError("El libro no esta prestado")
        self.prestado = True

    @property
    def numero_usuario(self):
        return self.numero_usuario

    @numero_usuario.setter
    def numero_usuario(self, numero_usuario):
        self.numero_usuario = numero_usuario

    @property
    def fecha_prestamo(self):
        return self.fecha_prestamo

    @fecha_prestamo.setter
    def fecha_prestamo(self, fecha_prestamo):

        self.fecha_prestamo = fecha_prestamo

    def mostrar_info(self):
        pass






