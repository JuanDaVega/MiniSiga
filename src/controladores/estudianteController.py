from modelos.estudiante import Estudiante
from persistencia.estudianteDAO import EstudianteDAO
from validaciones import correo_valido, documento_valido

class EstudianteController:
    def crear_estudiante(self, documento, nombres, apellidos, correo, fecha):
        if not documento_valido(documento):
            raise ValueError("Documento inválido")
        if not correo_valido(correo):
            raise ValueError("Correo inválido")

        est = Estudiante(documento, nombres, apellidos, correo, fecha)
        EstudianteDAO.insertar(est)
        return est

    def listar_estudiantes(self):
        return EstudianteDAO.obtener_todos()

    def eliminar_estudiante(self, documento):
        EstudianteDAO.eliminar(documento)
