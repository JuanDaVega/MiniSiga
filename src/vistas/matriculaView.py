import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from tkinter import ttk
from modelos.matricula import Matricula
from persistencia.matriculaDAO import MatriculaDAO
from persistencia.estudianteDAO import EstudianteDAO
from persistencia.cursoDAO import CursoDAO
from datetime import datetime

class MatriculaView(tb.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("📝 Gestión de Matrículas")
        self.geometry("800x600")
        self.resizable(False, False)

        self.crear_widgets()
        self.cargar_comboboxes()
        self.listar_matriculas()

    def crear_widgets(self):
        # --- Contenedor principal ---
        main_frame = tb.Frame(self, padding=20)
        main_frame.pack(fill="both", expand=True)

        # --- Título ---
        titulo = tb.Label(
            main_frame,
            text="📝 Gestión de Matrículas",
            font=("Helvetica", 20, "bold"),
            bootstyle=PRIMARY
        )
        titulo.pack(pady=10)

        # --- Formulario ---
        form_frame = tb.Frame(main_frame)
        form_frame.pack(fill="x", pady=10)

        # Estudiante
        tb.Label(form_frame, text="Estudiante:", font=("Helvetica", 11)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.estudiante_cb = ttk.Combobox(form_frame, width=40, state="readonly")
        self.estudiante_cb.grid(row=0, column=1, padx=5, pady=5)

        # Curso
        tb.Label(form_frame, text="Curso:", font=("Helvetica", 11)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.curso_cb = ttk.Combobox(form_frame, width=40, state="readonly")
        self.curso_cb.grid(row=1, column=1, padx=5, pady=5)

        # Nota
        tb.Label(form_frame, text="Nota:", font=("Helvetica", 11)).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.nota_entry = tb.Entry(form_frame, width=10)
        self.nota_entry.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # --- Botones ---
        botones_frame = tb.Frame(main_frame)
        botones_frame.pack(pady=10)

        tb.Button(botones_frame, text="➕ Agregar", bootstyle=SUCCESS, command=self.agregar_matricula, width=15).grid(row=0, column=0, padx=10)
        tb.Button(botones_frame, text="✏️ Editar", bootstyle=WARNING, command=self.editar_matricula, width=15).grid(row=0, column=1, padx=10)
        tb.Button(botones_frame, text="🗑️ Eliminar", bootstyle=DANGER, command=self.eliminar_matricula, width=15).grid(row=0, column=2, padx=10)
        tb.Button(botones_frame, text="📋 Listar", bootstyle=INFO, command=self.listar_matriculas, width=15).grid(row=0, column=3, padx=10)

        # --- Tabla de Matrículas ---
        self.tabla = tb.Treeview(
            main_frame,
            columns=("id", "estudiante", "curso", "nota", "fecha"),
            show="headings",
            bootstyle=PRIMARY
        )
        self.tabla.heading("id", text="ID")
        self.tabla.heading("estudiante", text="Estudiante")
        self.tabla.heading("curso", text="Curso")
        self.tabla.heading("nota", text="Nota")        
        self.tabla.heading("fecha", text="Fecha")

        self.tabla.column("id", width=50, anchor="center")
        self.tabla.column("estudiante", width=200)
        self.tabla.column("curso", width=150)
        self.tabla.column("nota", width=100, anchor="center")
        self.tabla.column("fecha", width=120, anchor="center")

        self.tabla.pack(fill="both", expand=True, pady=15)

    def cargar_comboboxes(self):
        # Cargar estudiantes
        estudiantes = EstudianteDAO.obtener_todos()
        self.estudiantes_map = {f"{e.nombres} {e.apellidos} ({e.documento})": e.documento for e in estudiantes}
        self.estudiante_cb["values"] = list(self.estudiantes_map.keys())

        # Cargar cursos
        cursos = CursoDAO.obtener_todos()
        self.cursos_map = {f"{c.nombre} ({c.codigo})": c.codigo for c in cursos}
        self.curso_cb["values"] = list(self.cursos_map.keys())

    def agregar_matricula(self):
        est = self.estudiante_cb.get()
        curso = self.curso_cb.get()
        nota = self.nota_entry.get().strip()

        if not est or not curso:
            messagebox.showerror("Error", "Debe seleccionar estudiante y curso", parent=self)
            return

        try:
            nota = float(nota) if nota else None
            if nota is not None and (nota < 0.0 or nota > 5.0):
                messagebox.showerror("Error", "La nota debe estar entre 0.0 y 5.0", parent=self)
                return
        except ValueError:
            messagebox.showerror("Error", "La nota debe ser un número válido", parent=self)
            return

        documento = self.estudiantes_map[est]
        codigo = self.cursos_map[curso]
        fecha = datetime.now().strftime("%Y-%m-%d")

        matricula = Matricula(None, documento, codigo, nota, fecha)
        try:
            MatriculaDAO.insertar(matricula)
            messagebox.showinfo("Éxito", "Matrícula registrada correctamente", parent=self)
            self.listar_matriculas()
            self.nota_entry.delete(0, "end")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar la matrícula:\n{e}", parent=self)

    def listar_matriculas(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)

        try:
            matriculas = MatriculaDAO.obtener_todas()
            if not matriculas:
                return

            # Mapear nombres
            estudiantes = {e.documento: f"{e.nombres} {e.apellidos}" for e in EstudianteDAO.obtener_todos()}
            cursos = {c.codigo: c.nombre for c in CursoDAO.obtener_todos()}

            for m in matriculas:
                estudiante_nombre = estudiantes.get(m.id_estudiante, m.id_estudiante)
                curso_nombre = cursos.get(m.codigo_curso, m.codigo_curso)
                self.tabla.insert("", "end", values=(m.id_matricula, estudiante_nombre, curso_nombre, m.nota, m.fecha))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las matrículas:\n{e}", parent=self)

    def eliminar_matricula(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Debe seleccionar una matrícula para eliminar", parent=self)
            return

        item = self.tabla.item(seleccion[0])
        id_matricula = item["values"][0]

        if messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar esta matrícula?", parent=self):
            try:
                MatriculaDAO.eliminar(id_matricula)
                messagebox.showinfo("Éxito", "Matrícula eliminada correctamente", parent=self)
                self.listar_matriculas()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar la matrícula:\n{e}", parent=self)

    def editar_matricula(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Debe seleccionar una matrícula para editar", parent=self)
            return

        item = self.tabla.item(seleccion[0])
        id_matricula, estudiante, curso, nota, fecha = item["values"]

        # Ventana emergente para editar
        edit_win = tb.Toplevel(self)
        edit_win.title("✏️ Editar Matrícula")
        edit_win.geometry("400x300")
        edit_win.resizable(False, False)

        # Estudiante
        tb.Label(edit_win, text="Estudiante:", font=("Helvetica", 11)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        est_cb = ttk.Combobox(edit_win, width=30, state="readonly")
        est_cb["values"] = list(self.estudiantes_map.keys())
        # Seleccionar el actual
        for k, v in self.estudiantes_map.items():
            if v == estudiante or k.startswith(estudiante):
                est_cb.set(k)
                break
        est_cb.grid(row=0, column=1, padx=5, pady=5)

        # Curso
        tb.Label(edit_win, text="Curso:", font=("Helvetica", 11)).grid(row=1, column=0, padx=5, pady=5, sticky="w")
        curso_cb = ttk.Combobox(edit_win, width=30, state="readonly")
        curso_cb["values"] = list(self.cursos_map.keys())
        for k, v in self.cursos_map.items():
            if v == curso or k.startswith(curso):
                curso_cb.set(k)
                break
        curso_cb.grid(row=1, column=1, padx=5, pady=5)

        # Nota
        tb.Label(edit_win, text="Nota:", font=("Helvetica", 11)).grid(row=2, column=0, padx=5, pady=5, sticky="w")
        nota_entry = tb.Entry(edit_win, width=10)
        nota_entry.insert(0, nota)
        nota_entry.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        def guardar_edicion():
            est = est_cb.get()
            curso = curso_cb.get()
            nota_val = nota_entry.get().strip()

            if not est or not curso:
                messagebox.showerror("Error", "Debe seleccionar estudiante y curso", parent=edit_win)
                return

            try:
                nota_val = float(nota_val) if nota_val else None
                if nota_val is not None and (nota_val < 0.0 or nota_val > 5.0):
                    messagebox.showerror("Error", "La nota debe estar entre 0.0 y 5.0", parent=edit_win)
                    return
            except ValueError:
                messagebox.showerror("Error", "La nota debe ser un número válido", parent=edit_win)
                return

            documento = self.estudiantes_map[est]
            codigo = self.cursos_map[curso]
            fecha_act = datetime.now().strftime("%Y-%m-%d")

            matricula = Matricula(id_matricula, documento, codigo, nota_val, fecha_act)
            try:
                MatriculaDAO.actualizar(matricula)
                messagebox.showinfo("Éxito", "Matrícula actualizada correctamente", parent=edit_win)
                self.listar_matriculas()
                edit_win.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar la matrícula:\n{e}", parent=edit_win)

        tb.Button(edit_win, text="💾 Guardar", bootstyle=SUCCESS, command=guardar_edicion).grid(row=3, column=0, columnspan=2, pady=15)
