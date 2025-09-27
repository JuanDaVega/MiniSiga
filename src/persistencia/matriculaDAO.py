import pandas as pd


from persistencia.database import get_connection
from modelos.matricula import Matricula

class MatriculaDAO:
    @staticmethod
    def insertar(matricula: Matricula):
        conn = get_connection()
        cursor = conn.cursor()

    # Verificar si ya existe
        cursor.execute("""
            SELECT COUNT(*) FROM matriculas
            WHERE id_estudiante = ? AND codigo_curso = ?
            """, (matricula.id_estudiante, matricula.codigo_curso))
    
        if cursor.fetchone()[0] > 0:
            conn.close()
            raise ValueError("El estudiante ya está matriculado en este curso.")

        cursor.execute("""
            INSERT INTO matriculas (id_estudiante, codigo_curso, nota, fecha) 
            VALUES (?, ?, ?, ?)
        """, (matricula.id_estudiante, matricula.codigo_curso, matricula.nota, matricula.fecha))
    
        conn.commit()
        conn.close()


    @staticmethod
    def obtener_todas():
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id, id_estudiante, codigo_curso, nota, fecha FROM matriculas")
            filas = cursor.fetchall()
            return [Matricula(*fila) for fila in filas]
        except Exception as e:
            print("Error al obtener matrículas:", e)
            raise
        finally:
            conn.close()
            
    @staticmethod
    def actualizar(matricula: Matricula):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE matriculas
        SET id_estudiante = ?, codigo_curso = ?, nota = ?, fecha = ?
        WHERE id = ?
    """, (matricula.id_estudiante, matricula.codigo_curso, matricula.nota, matricula.fecha, matricula.id_matricula))
        conn.commit()
        conn.close()


    @staticmethod
    def eliminar(id_matricula):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM matriculas WHERE id = ?", (id_matricula,))
            conn.commit()
        except Exception as e:
            print("Error al eliminar matrícula:", e)
            raise
        finally:
            conn.close()



    @staticmethod
    def obtener_promedios_por_curso():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT codigo_curso, AVG(nota) 
        FROM matriculas 
        GROUP BY codigo_curso
    """)
        filas = cursor.fetchall()
        conn.close()
        return filas

    @staticmethod
    def obtener_notas_altas_por_curso():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT codigo_curso, MAX(nota) 
        FROM matriculas 
        GROUP BY codigo_curso
    """)
        filas = cursor.fetchall()
        conn.close()
        return filas


    @staticmethod
    def obtener_dataframe():
        """
        Devuelve todas las matrículas en un DataFrame de pandas
        """
        conn = get_connection()
        query = """
        SELECT m.id, m.id_estudiante, e.nombres || ' ' || e.apellidos AS estudiante,
               m.codigo_curso, c.nombre AS curso, m.nota, m.fecha
        FROM matriculas m
        JOIN estudiantes e ON m.id_estudiante = e.id
        JOIN cursos c ON m.codigo_curso = c.codigo
        """
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    
    @staticmethod
    def obtener_notas_bajas_por_curso():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT codigo_curso, MIN(nota) 
        FROM matriculas 
        GROUP BY codigo_curso
        """)
        filas = cursor.fetchall()
        conn.close()
        return filas