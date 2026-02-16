CREATE_TABLE_LIBRO="""
CREATE TABLE IF NOT EXISTS libros (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    isbn              TEXT    NOT NULL UNIQUE CHECK(length(isbn) = 10),
    titulo            TEXT    NOT NULL,
    anio              INTEGER NOT NULL CHECK(anio BETWEEN 1500 AND 2026),
    fecha_adquisicion DATE    NOT NULL,
    prestado          INTEGER NOT NULL DEFAULT 0 CHECK(prestado IN (0, 1)),
    numero_usuario    INTEGER,
    fecha_prestamo    DATE
    );"""


