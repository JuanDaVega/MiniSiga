from modelos.curso import Curso
from persistencia.cursoDAO import CursoDAO

class CursoController:
    @staticmethod
    def crear_curso(codigo, nombre, creditos):
        curso = Curso(codigo, nombre, creditos)
        CursoDAO.insertar(curso)
        return curso

    @staticmethod
    def listar_cursos():
        return CursoDAO.obtener_todos()

    @staticmethod
    def eliminar_curso(codigo):
        CursoDAO.eliminar(codigo)


