import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from controladores.cursoController import CursoController

class CursoView(tb.Toplevel):
    def __init__(self, master=None, controller=None):
        super().__init__(master)
        self.controller = CursoController  # Guardamos el controlador

        self.title("📘 Gestión de Cursos")
        self.geometry("750x550")
        self.resizable(False, False)

        # --- Contenedor principal ---
        main_frame = tb.Frame(self, padding=15)
        main_frame.pack(fill="both", expand=True)

        # --- Título ---
        titulo = tb.Label(
            main_frame,
            text="📘 Gestión de Cursos",
            font=("Segoe UI", 20, "bold"),
            bootstyle=PRIMARY
        )
        titulo.pack(pady=10)

        # --- Frame de formulario ---
        form_card = tb.Labelframe(main_frame, text="Formulario", bootstyle="info")
        form_card.pack(fill="x", pady=10)

        # Código
        tb.Label(form_card, text="Código:", font=("Segoe UI", 11)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.codigo_entry = tb.Entry(form_card, width=35)
        self.codigo_entry.grid(row=0, column=1, padx=5, pady=5)

        # Nombre
        tb.Label(form_card, text="Nombre:", font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.nombre_entry = tb.Entry(form_card, width=35)
        self.nombre_entry.grid(row=1, column=1, padx=5, pady=5)

        # Créditos
        tb.Label(form_card, text="Créditos:", font=("Segoe UI", 11)).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.creditos_entry = tb.Entry(form_card, width=35)
        self.creditos_entry.grid(row=2, column=1, padx=5, pady=5)

        # --- Botones ---
        botones_frame = tb.Frame(main_frame)
        botones_frame.pack(pady=10)

        tb.Button(botones_frame, text="➕ Agregar", bootstyle=SUCCESS, command=self.agregar_curso, width=15).grid(row=0, column=0, padx=10)
        tb.Button(botones_frame, text="📋 Listar", bootstyle=INFO, command=self.listar_cursos, width=15).grid(row=0, column=1, padx=10)
        tb.Button(botones_frame, text="🧹 Limpiar", bootstyle=SECONDARY, command=self.limpiar, width=15).grid(row=0, column=2, padx=10)
        tb.Button(botones_frame, text="🗑️ Eliminar", bootstyle=DANGER, command=self.eliminar_curso, width=15).grid(row=0, column=3, padx=10)

        # --- Tabla de Cursos ---
        tabla_card = tb.Labelframe(main_frame, text="Listado de Cursos", bootstyle="primary")
        tabla_card.pack(fill="both", expand=True, pady=10)

        self.tabla = tb.Treeview(
            tabla_card,
            columns=("codigo", "nombre", "creditos"),
            show="headings",
            bootstyle=PRIMARY,
            height=12
        )
        self.tabla.heading("codigo", text="Código")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("creditos", text="Créditos")
        self.tabla.column("codigo", anchor="center", width=100)
        self.tabla.column("nombre", anchor="w", width=300)
        self.tabla.column("creditos", anchor="center", width=100)
        self.tabla.pack(fill="both", expand=True, pady=5)

    # --- Métodos ---
    def agregar_curso(self):
        codigo = self.codigo_entry.get()
        nombre = self.nombre_entry.get()
        creditos = self.creditos_entry.get()

        if not codigo or not nombre or not creditos:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        try:
            creditos = int(creditos)
        except ValueError:
            messagebox.showerror("Error", "Los créditos deben ser un número entero")
            return

        try:
            CursoController.crear_curso(codigo, nombre, creditos)
            messagebox.showinfo("Éxito", "Curso agregado correctamente")
            self.limpiar()
            self.listar_cursos()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def listar_cursos(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)
        cursos = CursoController.listar_cursos()
        for curso in cursos:
            self.tabla.insert("", "end", values=(curso.codigo, curso.nombre, curso.creditos))

    def limpiar(self):
        self.codigo_entry.delete(0, "end")
        self.nombre_entry.delete(0, "end")
        self.creditos_entry.delete(0, "end")

    def eliminar_curso(self):
        """Elimina un curso seleccionado de la tabla y BD"""
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un curso", parent=self)
            return
        datos = self.tabla.item(seleccionado)["values"]
        documento = datos[0]

        if messagebox.askyesno("Confirmar", f"¿Eliminar curso {documento}?", parent=self):
            try:
                self.controller.eliminar_curso(documento)
                self.listar_cursos()
                messagebox.showinfo("Éxito", "Curso eliminado", parent=self)
            except Exception as e:
                messagebox.showerror("Error", str(e), parent=self)