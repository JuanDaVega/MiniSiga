import re
from datetime import datetime
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from controladores.estudianteController import EstudianteController


class EstudianteView(tb.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("👨‍🎓 Gestión de Estudiantes")
        self.geometry("700x500")
        self.controller = EstudianteController()
        self.estudiante_editando = None  # Controla si estamos en edición

        # --- Contenedor principal ---
        main_frame = tb.Frame(self, padding=20)
        main_frame.pack(fill="both", expand=True)

        # --- Título ---
        titulo = tb.Label(
            main_frame,
            text="👨‍🎓 Gestión de Estudiantes",
            font=("Helvetica", 20, "bold"),
            bootstyle=PRIMARY
        )
        titulo.pack(pady=10)

        # --- Formulario ---
        form_frame = tb.Frame(main_frame)
        form_frame.pack(fill="x", pady=10)

        # Documento
        tb.Label(form_frame, text="Documento:", font=("Helvetica", 11)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.doc = tb.Entry(form_frame, width=30)
        self.doc.grid(row=0, column=1, padx=5, pady=5)

        # Nombres
        tb.Label(form_frame, text="Nombres:", font=("Helvetica", 11)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.nombres = tb.Entry(form_frame, width=30)
        self.nombres.grid(row=1, column=1, padx=5, pady=5)

        # Apellidos
        tb.Label(form_frame, text="Apellidos:", font=("Helvetica", 11)).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.apellidos = tb.Entry(form_frame, width=30)
        self.apellidos.grid(row=2, column=1, padx=5, pady=5)

        # Correo
        tb.Label(form_frame, text="Correo:", font=("Helvetica", 11)).grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.correo = tb.Entry(form_frame, width=30)
        self.correo.grid(row=3, column=1, padx=5, pady=5)

        # Fecha Nacimiento
        tb.Label(form_frame, text="Fecha Nac. (YYYY-MM-DD):", font=("Helvetica", 11)).grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.fecha = tb.Entry(form_frame, width=30)
        self.fecha.grid(row=4, column=1, padx=5, pady=5)

        # --- Botones ---
        botones_frame = tb.Frame(main_frame)
        botones_frame.pack(pady=10)

        tb.Button(botones_frame, text="➕ Agregar", bootstyle=SUCCESS, command=self.agregar_estudiante, width=15).grid(row=0, column=0, padx=10)
        tb.Button(botones_frame, text="📋 Listar", bootstyle=INFO, command=self.listar_estudiantes, width=15).grid(row=0, column=1, padx=10)
        tb.Button(botones_frame, text="✏️ Editar", bootstyle=WARNING, command=self.editar_estudiante, width=15).grid(row=0, column=2, padx=10)
        tb.Button(botones_frame, text="🗑️ Eliminar", bootstyle=DANGER, command=self.eliminar_estudiante, width=15).grid(row=0, column=3, padx=10)
        tb.Button(botones_frame, text="🧹 Limpiar", bootstyle=SECONDARY, command=self.limpiar, width=15).grid(row=0, column=4, padx=10)

        # --- Tabla de Estudiantes ---
        self.tabla = tb.Treeview(
            main_frame,
            columns=("doc", "nombres", "apellidos", "correo", "fecha"),
            show="headings",
            bootstyle=PRIMARY
        )
        self.tabla.heading("doc", text="Documento")
        self.tabla.heading("nombres", text="Nombres")
        self.tabla.heading("apellidos", text="Apellidos")
        self.tabla.heading("correo", text="Correo")
        self.tabla.heading("fecha", text="Fecha Nac.")
        self.tabla.pack(fill="both", expand=True, pady=15)

    # --- Métodos ---
    def agregar_estudiante(self):
        """Agrega o actualiza un estudiante"""
        documento = self.doc.get().strip()
        nombres = self.nombres.get().strip()
        apellidos = self.apellidos.get().strip()
        correo = self.correo.get().strip()
        fecha = self.fecha.get().strip()

        # --- Validaciones ---
        if not documento or not nombres or not apellidos or not correo or not fecha:
            messagebox.showwarning("Validación", "Todos los campos son obligatorios", parent=self)
            return
        if not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
            messagebox.showwarning("Validación", "Ingrese un correo válido", parent=self)
            return
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning("Validación", "La fecha debe tener formato YYYY-MM-DD", parent=self)
            return

        # --- Guardar en la base de datos ---
        try:
            if self.estudiante_editando:
                self.controller.actualizar_estudiante(documento, nombres, apellidos, correo, fecha)
                messagebox.showinfo("Éxito", "Estudiante actualizado correctamente", parent=self)
                self.estudiante_editando = None
            else:
                self.controller.crear_estudiante(documento, nombres, apellidos, correo, fecha)
                messagebox.showinfo("Éxito", "Estudiante agregado correctamente", parent=self)

            self.limpiar()
            self.listar_estudiantes()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el estudiante:\n{e}", parent=self)

    def listar_estudiantes(self):
        """Carga todos los estudiantes en la tabla."""
        for row in self.tabla.get_children():
            self.tabla.delete(row)
        try:
            for est in self.controller.listar_estudiantes():
                self.tabla.insert("", "end", values=(
                    est.documento, est.nombres, est.apellidos, est.correo, est.fecha_nacimiento
                ))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los estudiantes:\n{e}", parent=self)

    def editar_estudiante(self):
        """Carga un estudiante desde la tabla al formulario para editarlo"""
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un estudiante de la tabla", parent=self)
            return
        datos = self.tabla.item(seleccionado)["values"]

        self.doc.delete(0, "end")
        self.doc.insert(0, datos[0])
        self.nombres.delete(0, "end")
        self.nombres.insert(0, datos[1])
        self.apellidos.delete(0, "end")
        self.apellidos.insert(0, datos[2])
        self.correo.delete(0, "end")
        self.correo.insert(0, datos[3])
        self.fecha.delete(0, "end")
        self.fecha.insert(0, datos[4])

        self.estudiante_editando = datos[0]  # Guardamos el documento a editar

    def eliminar_estudiante(self):
        """Elimina un estudiante seleccionado de la tabla y BD"""
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un estudiante", parent=self)
            return
        datos = self.tabla.item(seleccionado)["values"]
        documento = datos[0]

        if messagebox.askyesno("Confirmar", f"¿Eliminar estudiante {documento}?", parent=self):
            try:
                self.controller.eliminar_estudiante(documento)
                self.listar_estudiantes()
                messagebox.showinfo("Éxito", "Estudiante eliminado", parent=self)
            except Exception as e:
                messagebox.showerror("Error", str(e), parent=self)

    def limpiar(self):
        """Limpia los campos del formulario"""
        self.doc.delete(0, "end")
        self.nombres.delete(0, "end")
        self.apellidos.delete(0, "end")
        self.correo.delete(0, "end")
        self.fecha.delete(0, "end")
        self.estudiante_editando = None
