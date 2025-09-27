import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
from datetime import datetime
import os
import tempfile

from controladores.matriculaController import MatriculaController


class ReportesView(tb.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("📊 Consultas y Reportes")
        self.geometry("1000x750")
        self.configure(bg='#f8f9fa')
        self.controller = MatriculaController()

        # Contenedor principal con padding reducido
        contenedor = tb.Frame(self, padding=20, bootstyle="light")
        contenedor.pack(fill="both", expand=True)

        # Header con card elegante más compacta
        header_card = tb.Frame(contenedor, padding=15, bootstyle="light", relief="flat")
        header_card.pack(fill="x", pady=(0, 20))
        
        # Título principal más compacto
        titulo = tb.Label(
            header_card,
            text="📊 Sistema de Consultas y Reportes",
            font=("Segoe UI", 18, "bold"),
            bootstyle="primary",
            anchor="center"
        )
        titulo.pack()
        
        # Subtítulo más pequeño
        subtitulo = tb.Label(
            header_card,
            text="Análisis estadístico de rendimiento académico",
            font=("Segoe UI", 10),
            bootstyle="secondary",
            anchor="center"
        )
        subtitulo.pack(pady=(3, 0))

        # Container principal para todas las cards más compacto
        main_cards_container = tb.Frame(contenedor, bootstyle="light")
        main_cards_container.pack(pady=(0, 15))

        # Primera fila - Cards de gráficos más compactas
        cards_row1 = tb.Frame(main_cards_container, bootstyle="light")
        cards_row1.pack(pady=(0, 8))

        # Card 1 - Promedios (más compacta)
        card1 = tb.Frame(cards_row1, padding=12, bootstyle="light", relief="raised", borderwidth=1)
        card1.grid(row=0, column=0, padx=8, pady=5, sticky="ew")
        
        icon1 = tb.Label(card1, text="📈", font=("Segoe UI", 18))
        icon1.pack()
        
        titulo1 = tb.Label(card1, text="Promedios", font=("Segoe UI", 10, "bold"), bootstyle="info")
        titulo1.pack(pady=(3, 0))
        
        desc1 = tb.Label(card1, text="Rendimiento promedio", 
                        font=("Segoe UI", 8), bootstyle="secondary", justify="center")
        desc1.pack(pady=(1, 6))
        
        btn1 = tb.Button(card1, text="Ver", bootstyle="primary-outline", 
                        command=self.grafico_promedios, width=10)
        btn1.pack()

        # Card 2 - Notas Altas (más compacta)
        card2 = tb.Frame(cards_row1, padding=12, bootstyle="light", relief="raised", borderwidth=1)
        card2.grid(row=0, column=1, padx=8, pady=5, sticky="ew")
        
        icon2 = tb.Label(card2, text="🏆", font=("Segoe UI", 18))
        icon2.pack()
        
        titulo2 = tb.Label(card2, text="Notas Altas", font=("Segoe UI", 10, "bold"), bootstyle="success")
        titulo2.pack(pady=(3, 0))
        
        desc2 = tb.Label(card2, text="Mejores calificaciones", 
                        font=("Segoe UI", 8), bootstyle="secondary", justify="center")
        desc2.pack(pady=(1, 6))
        
        btn2 = tb.Button(card2, text="Ver", bootstyle="success-outline", 
                        command=self.grafico_notas_altas, width=10)
        btn2.pack()

        # Card 3 - Notas Bajas (más compacta)
        card3 = tb.Frame(cards_row1, padding=12, bootstyle="light", relief="raised", borderwidth=1)
        card3.grid(row=0, column=2, padx=8, pady=5, sticky="ew")
        
        icon3 = tb.Label(card3, text="⚠️", font=("Segoe UI", 18))
        icon3.pack()
        
        titulo3 = tb.Label(card3, text="Notas Bajas", font=("Segoe UI", 10, "bold"), bootstyle="danger")
        titulo3.pack(pady=(3, 0))
        
        desc3 = tb.Label(card3, text="Áreas de atención", 
                        font=("Segoe UI", 8), bootstyle="secondary", justify="center")
        desc3.pack(pady=(1, 6))
        
        btn3 = tb.Button(card3, text="Ver", bootstyle="danger-outline", 
                        command=self.grafico_notas_bajas, width=10)
        btn3.pack()

        # Configurar columnas de la primera fila
        cards_row1.columnconfigure(0, weight=1, uniform="row1")
        cards_row1.columnconfigure(1, weight=1, uniform="row1")
        cards_row1.columnconfigure(2, weight=1, uniform="row1")

        # Segunda fila - Cards de PDF más compactas y en línea
        cards_row2 = tb.Frame(main_cards_container, bootstyle="light")
        cards_row2.pack()

        # Separador más sutil
        separator_label = tb.Label(cards_row2, text="📄 Exportar:", 
                                  font=("Segoe UI", 9, "bold"), bootstyle="info")
        separator_label.grid(row=0, column=0, padx=(0, 10), pady=2)

        # Card 4 - Exportar Gráfico (inline y compacta)
        card4 = tb.Frame(cards_row2, padding=8, bootstyle="light", relief="raised", borderwidth=1)
        card4.grid(row=0, column=1, padx=5, pady=2)
        
        btn4_frame = tb.Frame(card4, bootstyle="light")
        btn4_frame.pack()
        
        tb.Label(btn4_frame, text="📊", font=("Segoe UI", 14)).pack(side="left", padx=(0, 5))
        tb.Button(btn4_frame, text="Gráfico Actual", bootstyle="info-outline", 
                 command=self.exportar_grafico_actual, width=12).pack(side="left")

        # Card 5 - Reporte Completo (inline y compacta)
        card5 = tb.Frame(cards_row2, padding=8, bootstyle="light", relief="raised", borderwidth=1)
        card5.grid(row=0, column=2, padx=5, pady=2)
        
        btn5_frame = tb.Frame(card5, bootstyle="light")
        btn5_frame.pack()
        
        tb.Label(btn5_frame, text="📋", font=("Segoe UI", 14)).pack(side="left", padx=(0, 5))
        tb.Button(btn5_frame, text="Reporte Completo", bootstyle="warning-outline", 
                 command=self.generar_reporte_completo, width=14).pack(side="left")

        # Contenedor para gráficos con card elegante
        grafico_card = tb.Frame(contenedor, padding=15, bootstyle="light", relief="raised", borderwidth=1)
        grafico_card.pack(fill="both", expand=True)
        
        # Título de la sección de gráfico más compacto
        grafico_titulo = tb.Label(grafico_card, text="📊 Visualización de Datos", 
                                 font=("Segoe UI", 12, "bold"), bootstyle="info")
        grafico_titulo.pack(pady=(0, 10))
        
        # Frame interno para el gráfico
        self.grafico_frame = tb.Frame(grafico_card, bootstyle="light")
        self.grafico_frame.pack(fill="both", expand=True)
        
        # Variables para tracking del gráfico actual
        self.grafico_actual = None
        self.tipo_grafico_actual = None
        
        # Mensaje inicial
        self.mensaje_inicial = tb.Label(
            self.grafico_frame, 
            text="👆 Selecciona una opción para ver el gráfico correspondiente",
            font=("Segoe UI", 12),
            bootstyle="secondary"
        )
        self.mensaje_inicial.pack(expand=True)

    def limpiar_grafico(self):
        """Limpia el contenedor antes de dibujar un gráfico nuevo."""
        for widget in self.grafico_frame.winfo_children():
            widget.destroy()
        self.grafico_actual = None
        self.tipo_grafico_actual = None

    def grafico_promedios(self):
        self.limpiar_grafico()
        try:
            datos = self.controller.generar_estadisticas_pandas()
            if not datos["promedios"]:
                messagebox.showinfo("Info", "No hay datos para mostrar", parent=self)
                return

            cursos = list(datos["promedios"].keys())
            valores = list(datos["promedios"].values())

            # Configurar matplotlib con estilo básico
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(8, 5), facecolor='white')
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            
            # Colores elegantes para el gráfico circular
            colores = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#34495e']
            
            wedges, texts, autotexts = ax.pie(valores, labels=cursos, autopct="%1.1f%%", 
                                             startangle=90, colors=colores[:len(cursos)],
                                             explode=[0.05]*len(cursos), shadow=True)
            
            ax.set_title("Promedio de Notas por Curso", fontsize=14, fontweight='bold', pad=12)
            
            # Mejorar el aspecto del texto
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')

            canvas = FigureCanvasTkAgg(fig, master=self.grafico_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
            
            # Guardar referencia del gráfico actual
            self.grafico_actual = fig
            self.tipo_grafico_actual = "promedios"

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def grafico_notas_altas(self):
        self.limpiar_grafico()
        try:
            datos = self.controller.generar_estadisticas_pandas()
            if not datos["maximos"]:
                messagebox.showinfo("Info", "No hay datos para mostrar", parent=self)
                return

            cursos = list(datos["maximos"].keys())
            valores = list(datos["maximos"].values())

            # Configurar matplotlib con estilo básico
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(8, 5), facecolor='white')
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            
            # Gradient de colores verde para notas altas
            bars = ax.bar(cursos, valores, color='#27ae60', alpha=0.8, edgecolor='#2c3e50', linewidth=1.5)
            
            # Añadir valores en las barras
            for bar, valor in zip(bars, valores):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                       f'{valor:.1f}', ha='center', va='bottom', fontweight='bold')
            
            ax.set_title("Nota Más Alta por Curso", fontsize=14, fontweight='bold', pad=12)
            ax.set_ylabel("Calificación", fontsize=12, fontweight='bold')
            ax.set_xlabel("Cursos", fontsize=12, fontweight='bold')
            ax.set_ylim(0, 5.5)
            ax.grid(True, alpha=0.3)

            canvas = FigureCanvasTkAgg(fig, master=self.grafico_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
            
            # Guardar referencia del gráfico actual
            self.grafico_actual = fig
            self.tipo_grafico_actual = "notas_altas"

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def grafico_notas_bajas(self):
        """Genera un gráfico de barras con la nota más baja en cada curso."""
        self.limpiar_grafico()
        try:
            notas_bajas = self.controller.obtener_notas_bajas_por_curso()  # [(curso, min_nota), ...]
            if not notas_bajas:
                messagebox.showinfo("Info", "No hay datos para mostrar", parent=self)
                return

            cursos = [n[0] for n in notas_bajas]
            valores = [n[1] for n in notas_bajas]

            # Configurar matplotlib con estilo básico
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(8, 5), facecolor='white')
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            
            # Gradient de colores rojo para notas bajas
            bars = ax.bar(cursos, valores, color='#e74c3c', alpha=0.8, edgecolor='#2c3e50', linewidth=1.5)
            
            # Añadir valores en las barras
            for bar, valor in zip(bars, valores):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                       f'{valor:.1f}', ha='center', va='bottom', fontweight='bold')
            
            ax.set_title("Nota Más Baja por Curso", fontsize=14, fontweight='bold', pad=14)
            ax.set_ylabel("Calificación", fontsize=12, fontweight='bold')
            ax.set_xlabel("Cursos", fontsize=12, fontweight='bold')
            ax.set_ylim(0, 5.5)
            ax.grid(True, alpha=0.3)

            canvas = FigureCanvasTkAgg(fig, master=self.grafico_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
            
            # Guardar referencia del gráfico actual
            self.grafico_actual = fig
            self.tipo_grafico_actual = "notas_bajas"

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def exportar_grafico_actual(self):
        """Exporta el gráfico actual a PDF."""
        if self.grafico_actual is None:
            messagebox.showwarning("Advertencia", "No hay ningún gráfico para exportar. Genera un gráfico primero.", parent=self)
            return
            
        try:
            archivo = filedialog.asksaveasfilename(
                parent=self,
                title="Guardar gráfico como PDF",
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")]
            )
            
            if archivo:
                # Método más simple y compatible
                self.grafico_actual.savefig(archivo, format='pdf', dpi=300, bbox_inches='tight')
                messagebox.showinfo("Éxito", f"Gráfico exportado exitosamente:\n{archivo}", parent=self)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar gráfico: {str(e)}", parent=self)

    def generar_reporte_completo(self):
        """Genera un reporte completo en PDF con todos los gráficos y estadísticas."""
        if not REPORTLAB_AVAILABLE:
            messagebox.showerror("Error", "La librería reportlab no está instalada.\nInstálala con: pip install reportlab", parent=self)
            return
            
        try:
            archivo = filedialog.asksaveasfilename(
                parent=self,
                title="Guardar reporte completo como PDF",
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")]
            )
            
            if not archivo:
                return
                
            # Obtener datos
            datos = self.controller.generar_estadisticas_pandas()
            notas_bajas = self.controller.obtener_notas_bajas_por_curso()
            
            if not datos["promedios"] and not datos["maximos"] and not notas_bajas:
                messagebox.showinfo("Info", "No hay datos suficientes para generar el reporte", parent=self)
                return
            
            # Crear documento PDF
            doc = SimpleDocTemplate(archivo, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
            story = []
            styles = getSampleStyleSheet()
            
            # Estilos personalizados
            titulo_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Title'],
                fontSize=24,
                spaceAfter=30,
                textColor=colors.HexColor('#2c3e50'),
                alignment=1  # Centrado
            )
            
            subtitulo_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Heading1'],
                fontSize=16,
                spaceAfter=20,
                textColor=colors.HexColor('#3498db'),
                leftIndent=0
            )
            
            # Título del reporte
            story.append(Paragraph("📊 REPORTE DE ANÁLISIS ACADÉMICO", titulo_style))
            story.append(Paragraph(f"Generado el: {datetime.now().strftime('%d/%m/%Y - %H:%M:%S')}", styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Resumen ejecutivo
            story.append(Paragraph("📋 RESUMEN EJECUTIVO", subtitulo_style))
            
            if datos["promedios"]:
                total_cursos = len(datos["promedios"])
                promedio_general = sum(datos["promedios"].values()) / len(datos["promedios"])
                
                resumen_data = [
                    ["Métrica", "Valor"],
                    ["Total de Cursos Analizados", str(total_cursos)],
                    ["Promedio General", f"{promedio_general:.2f}"],
                    ["Mejor Curso (Promedio)", max(datos["promedios"], key=datos["promedios"].get)],
                    ["Curso con Mayor Desafío", min(datos["promedios"], key=datos["promedios"].get)]
                ]
                
                tabla_resumen = Table(resumen_data, colWidths=[3*inch, 2*inch])
                tabla_resumen.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(tabla_resumen)
                story.append(Spacer(1, 20))
            
            # Generar gráficos para el PDF
            temp_images = []
            
            # Gráfico 1: Promedios
            if datos["promedios"]:
                story.append(Paragraph("📈 ANÁLISIS DE PROMEDIOS POR CURSO", subtitulo_style))
                
                cursos = list(datos["promedios"].keys())
                valores = list(datos["promedios"].values())
                
                plt.style.use('default')
                fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                colores = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#34495e']
                wedges, texts, autotexts = ax.pie(valores, labels=cursos, autopct="%1.1f%%", 
                                                 startangle=90, colors=colores[:len(cursos)],
                                                 explode=[0.05]*len(cursos), shadow=True)
                
                ax.set_title("Distribución de Promedios por Curso", fontsize=16, fontweight='bold', pad=20)
                
                for autotext in autotexts:
                    autotext.set_color('white')
                    autotext.set_fontweight('bold')
                
                # Guardar imagen temporal con método más simple
                temp_img = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
                fig.savefig(temp_img.name, format='png', dpi=300, bbox_inches='tight')
                temp_images.append(temp_img.name)
                plt.close(fig)
                
                story.append(Image(temp_img.name, width=6*inch, height=3.6*inch))
                story.append(Spacer(1, 20))
                
                # Tabla de promedios
                promedio_data = [["Curso", "Promedio"]]
                for curso, promedio in sorted(datos["promedios"].items(), key=lambda x: x[1], reverse=True):
                    promedio_data.append([curso, f"{promedio:.2f}"])
                
                tabla_promedio = Table(promedio_data, colWidths=[3*inch, 2*inch])
                tabla_promedio.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(tabla_promedio)
                story.append(PageBreak())
            
            # Gráfico 2: Notas Altas
            if datos["maximos"]:
                story.append(Paragraph("🏆 ANÁLISIS DE NOTAS MÁS ALTAS", subtitulo_style))
                
                cursos = list(datos["maximos"].keys())
                valores = list(datos["maximos"].values())
                
                plt.style.use('default')
                fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                bars = ax.bar(cursos, valores, color='#27ae60', alpha=0.8, edgecolor='#2c3e50', linewidth=1.5)
                
                for bar, valor in zip(bars, valores):
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                           f'{valor:.1f}', ha='center', va='bottom', fontweight='bold')
                
                ax.set_title("Notas Más Altas por Curso", fontsize=16, fontweight='bold', pad=20)
                ax.set_ylabel("Calificación", fontsize=12, fontweight='bold')
                ax.set_xlabel("Cursos", fontsize=12, fontweight='bold')
                ax.set_ylim(0, 5.5)
                ax.grid(True, alpha=0.3)
                
                temp_img = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
                fig.savefig(temp_img.name, format='png', dpi=300, bbox_inches='tight')
                temp_images.append(temp_img.name)
                plt.close(fig)
                
                story.append(Image(temp_img.name, width=6*inch, height=3.6*inch))
                story.append(Spacer(1, 20))
            
            # Gráfico 3: Notas Bajas
            if notas_bajas:
                story.append(Paragraph("⚠️ ANÁLISIS DE NOTAS MÁS BAJAS", subtitulo_style))
                
                cursos = [n[0] for n in notas_bajas]
                valores = [n[1] for n in notas_bajas]
                
                plt.style.use('default')
                fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                bars = ax.bar(cursos, valores, color='#e74c3c', alpha=0.8, edgecolor='#2c3e50', linewidth=1.5)
                
                for bar, valor in zip(bars, valores):
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                           f'{valor:.1f}', ha='center', va='bottom', fontweight='bold')
                
                ax.set_title("Notas Más Bajas por Curso", fontsize=16, fontweight='bold', pad=20)
                ax.set_ylabel("Calificación", fontsize=12, fontweight='bold')
                ax.set_xlabel("Cursos", fontsize=12, fontweight='bold')
                ax.set_ylim(0, 5.5)
                ax.grid(True, alpha=0.3)
                
                temp_img = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
                fig.savefig(temp_img.name, format='png', dpi=300, bbox_inches='tight')
                temp_images.append(temp_img.name)
                plt.close(fig)
                
                story.append(Image(temp_img.name, width=6*inch, height=3.6*inch))
                story.append(Spacer(1, 20))
                
                # Recomendaciones
                story.append(Paragraph("💡 RECOMENDACIONES", subtitulo_style))
                recomendaciones = []
                
                for curso, nota in notas_bajas:
                    if nota < 2.0:
                        recomendaciones.append(f"• {curso}: Requiere atención inmediata (nota mínima: {nota:.1f})")
                    elif nota < 3.0:
                        recomendaciones.append(f"• {curso}: Necesita refuerzo académico (nota mínima: {nota:.1f})")
                
                if recomendaciones:
                    for recom in recomendaciones:
                        story.append(Paragraph(recom, styles['Normal']))
                        story.append(Spacer(1, 6))
            
            # Pie de página
            story.append(Spacer(1, 30))
            story.append(Paragraph("─" * 50, styles['Normal']))
            story.append(Paragraph("Sistema de Gestión Académica - Reporte generado automáticamente", styles['Normal']))
            
            # Generar PDF
            doc.build(story)
            
            # Limpiar imágenes temporales
            for temp_img in temp_images:
                try:
                    os.unlink(temp_img)
                except:
                    pass
            
            messagebox.showinfo("Éxito", f"Reporte completo generado exitosamente:\n{archivo}", parent=self)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar reporte completo: {str(e)}", parent=self)