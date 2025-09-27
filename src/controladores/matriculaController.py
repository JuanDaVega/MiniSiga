import pandas as pd
from modelos.matricula import Matricula
from persistencia.matriculaDAO import MatriculaDAO
import datetime

class MatriculaController:
    def __init__(self):
        self.dao = MatriculaDAO()  # aquí inicializas el DAO
    @staticmethod
    def crear_matricula(id_estudiante, codigo_curso, nota):
        fecha = datetime.date.today().strftime("%Y-%m-%d")
        matricula = Matricula(None, id_estudiante , codigo_curso, nota,fecha)
        MatriculaDAO.insertar(matricula)
        return matricula

    @staticmethod
    def listar_matriculas():
        return MatriculaDAO.obtener_todas()

    @staticmethod
    def eliminar_matricula(id_matricula):
        MatriculaDAO.eliminar(id_matricula)


    def obtener_promedios_por_curso(self):
        return self.dao.obtener_promedios_por_curso()

    def obtener_notas_altas_por_curso(self):
        return self.dao.obtener_notas_altas_por_curso()

    
    def generar_estadisticas_pandas(self):
        
        matriculas = self.dao.obtener_todas()
        if not matriculas:
            return {"promedios": {}, "maximos": {}, "minimos": {}}

        df = pd.DataFrame([{
            "curso": m.codigo_curso,
            "nota": m.nota
        } for m in matriculas])

        promedios = df.groupby("curso")["nota"].mean().to_dict()
        maximos = df.groupby("curso")["nota"].max().to_dict()
        minimos = df.groupby("curso")["nota"].min().to_dict()

        return {
            "promedios": promedios,
            "maximos": maximos,
            "minimos": minimos
        }
    
    def obtener_notas_bajas_por_curso(self):
        return self.dao.obtener_notas_bajas_por_curso()