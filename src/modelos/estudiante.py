class Estudiante:
    def __init__(self, documento, nombres, apellidos, correo, fecha_nacimiento):
        self.documento = documento
        self.nombres = nombres
        self.apellidos = apellidos
        self.correo = correo
        self.fecha_nacimiento = fecha_nacimiento

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.documento})"
