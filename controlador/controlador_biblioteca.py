import csv
from datos.crear_tablas import conectar
from datetime import datetime


class Biblioteca:


    def crear_libro(self, *, id, isbn, titulo, anio,
                    fecha_adquisicion, prestado,
                    numero_usuario, fecha_prestamo):

        con = conectar()
        cursor = con.cursor()

        cursor.execute("""
            INSERT INTO libros 
            (id, isbn, titulo, anio, fecha_adquisicion,
             prestado, numero_usuario, fecha_prestamo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (id, isbn, titulo, anio,
              fecha_adquisicion, prestado,
              numero_usuario, fecha_prestamo))

        con.commit()
        con.close()


    def mostrar_libro(self):
        con = conectar()
        cursor = con.cursor()

        cursor.execute("SELECT * FROM libros")
        datos = cursor.fetchall()

        con.close()
        return datos

    def editar_libro(self, id, titulo=None,
                     anio=None,
                     fecha_adquisicion=None,
                     prestado=None,
                     numero_usuario=None,
                     fecha_prestamo=None):

        con = conectar()
        cursor = con.cursor()

        cursor.execute("SELECT * FROM libros WHERE id=?", (id,))
        if cursor.fetchone() is None:
            con.close()
            raise Exception("Libro no encontrado")


        campos = []
        valores = []

        if titulo is not None:
            campos.append("titulo=?")
            valores.append(titulo)

        if anio is not None:
            campos.append("anio=?")
            valores.append(anio)

        if fecha_adquisicion is not None:
            campos.append("fecha_adquisicion=?")
            valores.append(fecha_adquisicion)

        if prestado is not None:
            campos.append("prestado=?")
            valores.append(prestado)

        if numero_usuario is not None:
            campos.append("numero_usuario=?")
            valores.append(numero_usuario)

        if fecha_prestamo is not None:
            campos.append("fecha_prestamo=?")
            valores.append(fecha_prestamo)

        if not campos:
            con.close()
            raise Exception("No hay campos para actualizar")

        valores.append(id)

        query = f"UPDATE libros SET {', '.join(campos)} WHERE id=?"
        cursor.execute(query, valores)

        con.commit()
        con.close()


    def eliminar_elemento(self, id):
        con = conectar()
        cursor = con.cursor()

        cursor.execute("DELETE FROM libros WHERE id=?", (id,))

        con.commit()
        con.close()


    def exportar_csv(self):

        con = conectar()
        cursor = con.cursor()

        cursor.execute("SELECT * FROM libros")
        datos = cursor.fetchall()

        con.close()

        with open("utilidades/biblioteca.csv", "w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)

            # Encabezados correctos
            writer.writerow([ "id","isbn","titulo","anio","fecha_adquisicion", "prestado", "numero_usuario", "fecha_prestamo"
            ])

            writer.writerows(datos)
