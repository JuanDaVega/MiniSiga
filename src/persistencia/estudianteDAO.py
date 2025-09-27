from persistencia.database import get_connection
from modelos.estudiante import Estudiante

class EstudianteDAO:
    @staticmethod
    def insertar(estudiante: Estudiante):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO estudiantes (documento, nombres, apellidos, correo, fecha_nacimiento)
            VALUES (?, ?, ?, ?, ?)
        """, (estudiante.documento, estudiante.nombres, estudiante.apellidos,
              estudiante.correo, estudiante.fecha_nacimiento))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener_todos():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT documento, nombres, apellidos, correo, fecha_nacimiento FROM estudiantes")
        rows = cur.fetchall()
        conn.close()
        return [Estudiante(*row) for row in rows]

    @staticmethod
    def eliminar(documento):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM estudiantes WHERE documento=?", (documento,))
        conn.commit()
        conn.close()
