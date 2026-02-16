from articulos import Articulos
from prestable import Prestable

class Libros(Articulos,Prestable):

    def __init__(self,*,titulo,anio,fecha_adquisicion,isbn,**kwargs):
        Articulos.__init__(self, titulo, anio, fecha_adquisicion)
        Prestable.__init__(self)

        self.isbn=self.validar_isbn(isbn)


    @staticmethod
    def validar_isbn(isbn):
        if len(isbn) != 10 or not isbn.isdigit():
            raise ValueError("ISBN invalido")

        suma= sum(int(dig) * (10 -1) for i,dig in enumerate (isbn))
        if suma % 11 !=0:
            raise ValueError("ISBN-10 no valido")
        return isbn