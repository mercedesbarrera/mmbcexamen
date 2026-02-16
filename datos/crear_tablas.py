import sqlite3
from datos import script_tablas

def conectar():
    return sqlite3.connect("articulo.db")

def crear_tablas():
    con=conectar()
    cursor=con.cursor()

    cursor.execute(script_tablas.CREATE_TABLE_LIBRO)

    con.commit()
    con.close()

