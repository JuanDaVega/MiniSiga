import ttkbootstrap as tb
from ttkbootstrap.constants import *
from vistas.estudianteView import EstudianteView
from vistas.cursoView import CursoView
from vistas.matriculaView import MatriculaView
from vistas.reportesView import ReportesView

class Dashboard(tb.Window):
    def __init__(self):
        super().__init__(themename="flatly")
        self.title("MiniSIGA - Dashboard Moderno")
        self.geometry("1100x700")
        self.resizable(False, False)

        # ========= ESTILOS =========
        style = tb.Style()
        style.configure("Card.TFrame", padding=20)
        style.configure("Card.TLabel", font=("Segoe UI", 11), foreground="#082847")
        style.configure("Title.TLabel", font=("Segoe UI", 24, "bold"))

        # ========= ENCABEZADO =========
        header = tb.Frame(self, bootstyle="primary")
        header.pack(fill="x")

        titulo = tb.Label(
            header,
            text="📊 MiniSIGA - Panel Principal",
            style="Title.TLabel",
            bootstyle="inverse-primary"
        )
        titulo.pack(pady=15)

        # ========= CONTENEDOR PRINCIPAL =========
        self.contenedor = tb.Frame(self, padding=30)
        self.contenedor.pack(expand=True, fill="both")

        self.contenedor.grid_rowconfigure((0, 1), weight=1)
        self.contenedor.grid_columnconfigure((0, 1), weight=1)

        # ========= PANEL CENTRAL (para cargar vistas) =========
        self.panel_central = tb.Frame(self, padding=10, bootstyle="light")
        self.panel_central.pack(expand=True, fill="both")

        # ========= PANELES =========
        self.crear_card(
            self.contenedor,
            "👨‍🎓 Gestión de Estudiantes",
            "Administra la información de los estudiantes registrados.\n"
            "Incluye opciones para añadir, consultar, actualizar y eliminar.",
            EstudianteView,
            0, 0, SUCCESS
        )

        self.crear_card(
            self.contenedor,
            "📘 Gestión de Cursos",
            "Permite crear y administrar cursos disponibles.\n"
            "Puedes definir asignaturas, actualizar su info y asignar docentes.",
            CursoView,
            0, 1, SUCCESS
        )

        self.crear_card(
            self.contenedor,
            "📝 Gestión de Matrículas",
            "Inscripciones de estudiantes a los cursos.\n"
            "Controla qué alumnos están matriculados y sigue su rendimiento.",
            MatriculaView,
            1, 0, SUCCESS
        )

        self.crear_card(
            self.contenedor,
            "⚙️ Consultas y reportes",
            "Ver promedios.\n" 
            "Notas altas en los cursos. \n" 
            "Descargar reporte",
            ReportesView,   # aquí abres la ventana
        1, 1, SUCCESS
)


    def crear_card(self, parent, titulo, descripcion, ventana, fila, columna, color):
        """ Crea un card estilizado con botón """
        card = tb.Frame(parent, style="Card.TFrame", bootstyle="light")
        card.grid(row=fila, column=columna, padx=20, pady=20, sticky="nsew")

        # Título del card
        label_titulo = tb.Label(
            card, text=titulo,
            font=("Segoe UI", 14, "bold"),
            bootstyle=color
        )
        label_titulo.pack(anchor="center", pady=10)

        # Descripción
        label_desc = tb.Label(
            card,
            text=descripcion,
            style="Card.TLabel",
            wraplength=350,
            justify="center"
        )
        label_desc.pack(pady=10)

        # Botón principal
        def abrir_vista():
            # Limpiar panel central
            for widget in self.panel_central.winfo_children():
                widget.destroy()
            # Cargar nueva vista
            if ventana:
                vista = ventana(self.panel_central)
                vista.pack(fill="both", expand=True)

        boton = tb.Button(
            card,
            text="Abrir",
            bootstyle=(color, "outline-toolbutton"),
            width=18,
            command=abrir_vista
        )
        boton.pack(pady=15)
