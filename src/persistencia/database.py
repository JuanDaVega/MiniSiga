# src/database.py
import sqlite3

DB_NAME = "MiniSIGA.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        documento TEXT UNIQUE NOT NULL,
        nombres TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        correo TEXT UNIQUE,
        fecha_nacimiento DATE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cursos (
        codigo TEXT PRIMARY KEY,
        nombre TEXT NOT NULL,
        creditos INTEGER,
        docente TEXT
    )
    """)


    cursor.execute("""
CREATE TABLE IF NOT EXISTS matriculas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_estudiante INTEGER,
    codigo_curso TEXT,
    nota REAL CHECK (nota >= 0.0 AND nota <= 5.0),
    fecha DATETIME,
    FOREIGN KEY(id_estudiante) REFERENCES estudiantes(id),
    FOREIGN KEY(codigo_curso) REFERENCES cursos(codigo)
    UNIQUE(id_estudiante, codigo_curso)
)
""")


    conn.commit()
    conn.close()
