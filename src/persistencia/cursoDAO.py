from persistencia.database import get_connection
from modelos.curso import Curso

class CursoDAO:
    @staticmethod
    def insertar(curso: Curso):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO cursos (codigo, nombre, creditos) 
            VALUES (?, ?, ?)
        """, (curso.codigo, curso.nombre, curso.creditos))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener_todos():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT codigo, nombre, creditos FROM cursos")
        filas = cursor.fetchall()
        conn.close()
        return [Curso(*fila) for fila in filas]

    @staticmethod
    def eliminar(codigo):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cursos WHERE codigo = ?", (codigo,))
        conn.commit()
        conn.close()
