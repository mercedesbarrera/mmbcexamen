from datetime import date

def formatear_titulo(titulo: str) -> str:

    return titulo.strip().capitalize()

def validar_anio(anio: int) -> bool:

    return 1500 <= anio <= date.today().year
