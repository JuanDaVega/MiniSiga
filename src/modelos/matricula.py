class Matricula:
    def __init__(self, id_matricula, id_estudiante, codigo_curso, nota , fecha):
        self.id_matricula = id_matricula
        self.id_estudiante = id_estudiante
        self.codigo_curso = codigo_curso
        self.nota= nota
        self.fecha = fecha

    def __str__(self):
        return f"Matrícula {self.id_matricula}: Estudiante {self.id_estudiante} en Curso {self.codigo_curso} con nota ({self.nota})"
